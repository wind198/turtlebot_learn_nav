# Python Monorepo Architecture Standard

You are building a scalable enterprise backend system in Python.

The system is a monorepo composed of multiple isolated applications sharing only core infrastructure and contracts.

The architecture prioritizes:

- explicitness over abstraction
- readability over theoretical purity
- independent application evolution
- event-driven cross-app communication
- minimal coupling
- constructor injection over DI magic
- composition used only for wiring, not business logic

---

## High-Level Structure

```text
.
├── cmd/
├── core/
├── contracts/
├── apps/
├── tests/
├── pyproject.toml
└── uv.lock / poetry.lock
```

---

## 1. cmd/ — Entry Points Only

Each executable process lives here.

### Rules

- no business logic
- no dependency graph complexity
- no route definitions
- only process bootstrapping

```text
cmd/
├── api/
│   └── main.py
├── worker/
│   └── main.py
├── websocket/
│   └── main.py
└── scheduler/
    └── main.py
```

### Example

```python
# cmd/api/main.py

import uvicorn

from apps.api.app import create_app

app = create_app()

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

---

## 2. core/ — Shared Platform Infrastructure Only

`core/` contains reusable technical primitives.

### Allowed

- database clients
- cache clients
- messaging clients
- logging
- config
- telemetry
- HTTP clients

### Forbidden

- business logic
- domain rules
- application workflows
- repositories
- use cases
- stores

```text
core/
├── database/
├── cache/
├── messaging/
├── logging/
├── config/
├── telemetry/
└── httpclient/
```

### Example

```python
# core/database/postgres.py

class PostgresClient:
    def __init__(self, pool):
        self.pool = pool
```

---

## 3. contracts/ — Cross-App Communication Only

`contracts/` is the shared language layer.

### Rules

- no behavior
- no orchestration
- no dependency on `core/`
- no dependency on `apps/`
- stable and minimal

```text
contracts/
├── events/
├── dto/
├── types/
└── errors/
```

### Example Event

```python
# contracts/events/mission_assigned.py

from dataclasses import dataclass


@dataclass(frozen=True)
class MissionAssignedEvent:
    mission_id: str
    robot_id: str
    timestamp: int
```

### Example DTO

```python
# contracts/dto/user_identity.py

from dataclasses import dataclass


@dataclass(frozen=True)
class UserIdentity:
    id: str
    role: str
```

---

## 4. apps/ — Fully Isolated Applications

Each app is a self-contained backend system.

Apps never import other apps.

Apps may only depend on:

- `core/`
- `contracts/`

```text
apps/
├── api/
├── worker/
├── websocket/
└── scheduler/
```

### 4.1 Application Structure

Each app follows this structure:

```text
apps/<app_name>/
├── __init__.py
├── app.py
└── modules/
    ├── __init__.py
    └── <module_name>/
        ├── __init__.py
        ├── module.py
        ├── bootstrap/
        ├── interface/
        ├── application/
        ├── domain/
        ├── infrastructure/
        └── store/
```

### 4.2 module.py — Module Composition Root

`module.py` is the Python equivalent of Go `module.go`.

It is responsible for explicit dependency wiring.

**Allowed**

- instantiate repositories
- instantiate use cases
- instantiate handlers
- register routes
- register event consumers
- register schedulers
- expose module-level dependencies

**Forbidden**

- business logic
- domain decisions
- DB queries
- runtime branching
- orchestration
- request handling logic

**Example**

```python
# apps/api/modules/users/module.py

from .application.internal.create_user import CreateUserUseCase
from .application.public.get_user_identity import GetUserIdentityUseCase
from .infrastructure.persistence.user_repository import UserRepository
from .interface.http.create_user_handler import CreateUserHandler
from .interface.http.routes import register_user_routes


class UsersModule:
    def __init__(self, *, db, event_bus):
        repository = UserRepository(db=db)

        self.create_user_usecase = CreateUserUseCase(
            repository=repository,
            event_bus=event_bus,
        )

        self.get_user_identity_usecase = GetUserIdentityUseCase(
            repository=repository,
        )

        self.create_user_handler = CreateUserHandler(
            usecase=self.create_user_usecase,
        )

    def register_http(self, router):
        register_user_routes(
            router=router,
            create_user_handler=self.create_user_handler,
        )
```

### 4.3 `__init__.py` Usage

Use `__init__.py` minimally.

**Recommended locations**

- `apps/__init__.py`
- `apps/api/__init__.py`
- `apps/api/modules/__init__.py`
- `apps/api/modules/users/__init__.py`

Avoid turning `__init__.py` into a hidden dependency graph.

**Good**

```python
# apps/api/modules/users/__init__.py

from .module import UsersModule

__all__ = ["UsersModule"]
```

**Bad**

```python
from .application.internal.create_user import *
from .infrastructure.persistence.user_repository import *
from .interface.http.create_user_handler import *
```

---

## 5. interface/ — Transport Layer

Handles all external inputs.

### Allowed

- HTTP
- gRPC
- WebSocket
- events
- cron jobs

### Forbidden

- business logic
- database access
- orchestration

```text
interface/
├── http/
├── grpc/
├── ws/
└── event/
```

### HTTP Handler Example

```python
# apps/api/modules/users/interface/http/create_user_handler.py

from .schemas import CreateUserRequest


class CreateUserHandler:
    def __init__(self, *, usecase):
        self.usecase = usecase

    async def handle(self, request: CreateUserRequest):
        return await self.usecase.execute(request)
```

### FastAPI Routes Example

```python
# apps/api/modules/users/interface/http/routes.py

from fastapi import APIRouter

from .schemas import CreateUserRequest


def register_user_routes(
    *,
    router: APIRouter,
    create_user_handler,
) -> None:
    @router.post("/users")
    async def create_user(request: CreateUserRequest):
        return await create_user_handler.handle(request)
```

### HTTP Schema Example

```python
# apps/api/modules/users/interface/http/schemas.py

from pydantic import BaseModel


class CreateUserRequest(BaseModel):
    email: str
    name: str
```

Transport schemas stay in `interface/`.

They must not leak into `domain/`.

---

## 6. application/ — Orchestration Layer

This is the most important layer.

### Responsibilities

- workflows
- use cases
- coordination
- transactions
- side effects
- policies

```text
application/
├── public/
├── internal/
├── coordinators/
├── policies/
├── dto/
└── mappers/
```

### 6.1 public/ — Cross-App Safe APIs

Used by other layers only when explicitly exposed by the owning app.

**Rules**

- stable contracts
- no heavy orchestration
- safe to expose
- return DTOs/contracts, not infrastructure models

```python
# apps/api/modules/users/application/public/get_user_identity.py

from contracts.dto.user_identity import UserIdentity


class GetUserIdentityUseCase:
    def __init__(self, *, repository):
        self.repository = repository

    async def execute(self, user_id: str) -> UserIdentity:
        user = await self.repository.get_by_id(user_id)

        return UserIdentity(
            id=user.id,
            role=user.role,
        )
```

### 6.2 internal/ — Private Workflows

Private app workflows live here.

They are not imported outside the module/app.

```python
# apps/api/modules/users/application/internal/create_user.py

from contracts.events.user_created import UserCreatedEvent

from ..dto.create_user_command import CreateUserCommand
from ...domain.rules.email import normalize_email


class CreateUserUseCase:
    def __init__(self, *, repository, event_bus):
        self.repository = repository
        self.event_bus = event_bus

    async def execute(self, command: CreateUserCommand):
        email = normalize_email(command.email)

        user = await self.repository.create(
            email=email,
            name=command.name,
        )

        await self.event_bus.publish(
            UserCreatedEvent(
                user_id=user.id,
                email=user.email,
            )
        )

        return user
```

### 6.3 coordinators/

Reusable orchestration inside the same app.

Examples:

- onboarding flow
- mission assignment flow
- billing activation flow

```python
# application/coordinators/onboarding.py

class OnboardingCoordinator:
    def __init__(self, *, create_user, send_welcome_email):
        self.create_user = create_user
        self.send_welcome_email = send_welcome_email

    async def execute(self, command):
        user = await self.create_user.execute(command)
        await self.send_welcome_email.execute(user.id)
        return user
```

### 6.4 policies/

Application-level decision rules.

Examples:

- retry rules
- access policies
- rate limits
- workflow eligibility

```python
# application/policies/retry_policy.py

class RetryPolicy:
    def should_retry(self, attempt: int) -> bool:
        return attempt < 3
```

---

## 7. domain/ — Pure Business Logic

### Rules

- no framework imports
- no IO
- no DB
- no HTTP
- no Pydantic dependency
- no SQLAlchemy dependency
- no FastAPI dependency

```text
domain/
├── entities/
├── rules/
├── events/
└── errors/
```

### Example Rule

```python
# domain/rules/robot_assignment.py

def can_assign_robot(robot) -> bool:
    return robot.status == "idle"
```

### Example Domain Error

```python
# domain/errors.py

class RobotUnavailableError(Exception):
    pass
```

---

## 8. infrastructure/ — App-Specific Integrations

Concrete implementations live here.

### Rules

- module-scoped
- not shared globally
- concrete implementations only
- may depend on `core/`
- may use DB/cache/external clients

```text
infrastructure/
├── persistence/
├── external/
├── cache/
└── utils/
```

### Repository Example

```python
# infrastructure/persistence/user_repository.py

class UserRepository:
    def __init__(self, *, db):
        self.db = db

    async def create(self, *, email: str, name: str):
        query = """
        INSERT INTO users (email, name)
        VALUES ($1, $2)
        RETURNING id, email, name, role
        """

        return await self.db.fetchrow(query, email, name)

    async def get_by_id(self, user_id: str):
        query = """
        SELECT id, email, name, role
        FROM users
        WHERE id = $1
        """

        return await self.db.fetchrow(query, user_id)
```

---

## 9. store/ — Runtime State

Used for:

- WebSocket sessions
- in-memory coordination
- runtime tracking

Not used for:

- business rules
- persistence abstraction
- cross-app state sharing

```text
store/
├── user_store.py
├── mission_store.py
└── session_store.py
```

### Example

```python
# store/session_store.py

class SessionStore:
    def __init__(self):
        self.sessions = {}

    def add(self, user_id: str, session):
        self.sessions[user_id] = session

    def get(self, user_id: str):
        return self.sessions.get(user_id)
```

---

## 10. Dependency Injection Rules

Python DI is explicit constructor injection.

No heavy DI framework by default.

### Allowed

- constructor injection
- explicit composition in `module.py`
- app-level infrastructure container
- lifecycle setup in `app.py`

### Forbidden

- global service locator
- hidden dependency containers
- runtime auto-wiring
- business logic inside providers
- FastAPI `Depends` as the application DI system

### 10.1 Recommended Infrastructure Container

```python
# apps/api/app.py

from fastapi import FastAPI, APIRouter

from core.database.postgres import create_postgres_pool
from core.messaging.event_bus import EventBus
from apps.api.modules.users import UsersModule


class Infra:
    def __init__(self, *, db, event_bus):
        self.db = db
        self.event_bus = event_bus


async def create_infra() -> Infra:
    db = await create_postgres_pool()
    event_bus = EventBus()

    return Infra(
        db=db,
        event_bus=event_bus,
    )


def create_app() -> FastAPI:
    app = FastAPI()
    router = APIRouter()

    @app.on_event("startup")
    async def startup():
        infra = await create_infra()

        users_module = UsersModule(
            db=infra.db,
            event_bus=infra.event_bus,
        )

        users_module.register_http(router)

        app.include_router(router)

        app.state.infra = infra
        app.state.users_module = users_module

    return app
```

### 10.2 FastAPI Depends Rule

FastAPI `Depends` may be used only at the transport edge.

**Allowed**

- request auth
- request-scoped user context
- headers
- permissions
- session extraction

**Forbidden**

- wiring repositories
- wiring use cases
- owning business dependency graph

**Good**

```python
async def get_current_user(...):
    ...
```

**Bad**

```python
def get_create_user_usecase():
    repo = UserRepository(...)
    return CreateUserUseCase(repo)
```

---

## 11. Cross-App Rules

Apps must not:

- import other apps
- share domain logic
- share stores
- share application layer
- directly call another app's repositories/use cases

**Allowed communication pattern**

API App → emits event → Worker App reacts

**Example**

```python
await event_bus.publish(
    MissionAssignedEvent(
        mission_id=mission_id,
        robot_id=robot_id,
        timestamp=timestamp,
    )
)
```

---

## 12. Event Consumer Example

```python
# apps/worker/modules/missions/interface/event/mission_assigned_consumer.py

class MissionAssignedConsumer:
    def __init__(self, *, usecase):
        self.usecase = usecase

    async def handle(self, event):
        await self.usecase.execute(event)
```

```python
# apps/worker/modules/missions/module.py

from .application.internal.process_assigned_mission import ProcessAssignedMissionUseCase
from .interface.event.mission_assigned_consumer import MissionAssignedConsumer


class MissionsModule:
    def __init__(self, *, db, event_bus):
        self.process_assigned_mission = ProcessAssignedMissionUseCase(
            repository=MissionRepository(db=db),
        )

        self.mission_assigned_consumer = MissionAssignedConsumer(
            usecase=self.process_assigned_mission,
        )

        event_bus.subscribe(
            "MissionAssignedEvent",
            self.mission_assigned_consumer.handle,
        )
```

---

## 13. Naming Conventions

### Files

Use `snake_case.py`.

**Good**

- `create_user.py`
- `user_repository.py`
- `mission_assigned_consumer.py`

**Bad**

- `CreateUser.py`
- `userRepository.py`
- `handlers.py`

### Classes

Use PascalCase.

```python
class CreateUserUseCase:
    ...
```

### Use Cases

Use `UseCase` suffix.

- `CreateUserUseCase`
- `GetUserIdentityUseCase`
- `ProcessAssignedMissionUseCase`

### Repositories

Use `Repository` suffix.

- `UserRepository`
- `MissionRepository`

### Handlers / Consumers

Use explicit transport suffixes.

- `CreateUserHandler`
- `MissionAssignedConsumer`
- `SessionWebSocketHandler`

---

## 14. Testing Structure

Recommended:

```text
tests/
├── unit/
│   └── apps/
│       └── api/
│           └── modules/
│               └── users/
│                   ├── domain/
│                   └── application/
├── integration/
│   └── apps/
└── e2e/
```

### Unit Test Example

```python
# tests/unit/apps/api/modules/users/application/test_create_user.py

import pytest

from apps.api.modules.users.application.internal.create_user import CreateUserUseCase


class FakeRepository:
    async def create(self, *, email, name):
        return type(
            "User",
            (),
            {
                "id": "user_1",
                "email": email,
                "name": name,
                "role": "user",
            },
        )


class FakeEventBus:
    def __init__(self):
        self.events = []

    async def publish(self, event):
        self.events.append(event)


@pytest.mark.asyncio
async def test_create_user_publishes_event():
    repo = FakeRepository()
    bus = FakeEventBus()

    usecase = CreateUserUseCase(
        repository=repo,
        event_bus=bus,
    )

    result = await usecase.execute(
        type(
            "Command",
            (),
            {
                "email": "USER@EXAMPLE.COM",
                "name": "User",
            },
        )
    )

    assert result.email == "user@example.com"
    assert len(bus.events) == 1
```

---

## 15. Import Rules

**Allowed**

```text
apps/api/modules/users/application
    → apps/api/modules/users/domain
    → contracts
```

```text
apps/api/modules/users/infrastructure
    → core
```

**Forbidden**

```text
apps/api
    → apps/worker
```

```text
domain
    → infrastructure
```

```text
domain
    → FastAPI / SQLAlchemy / Pydantic
```

---

## 16. End-to-End Flow

### HTTP Request

```text
HTTP Handler
→ application/internal use case
→ domain rules
→ repository
→ store update
→ event emitted
```

### Event Flow

```text
API App emits event
→ Worker App receives event
→ Worker internal use case executes
→ Worker infrastructure updates state
```

---

## 17. Final Mental Model

| Concept       | Role                              |
|---------------|-----------------------------------|
| Apps          | independent backend systems       |
| Core          | infrastructure primitives         |
| Contracts     | shared language                   |
| `module.py`   | explicit composition root         |
| Application   | orchestration                     |
| Domain        | pure business logic               |
| Store         | runtime state only                |
| DI            | constructor injection only        |

---

## 18. Hard Rules

- Apps never import other apps.
- Core never contains business logic.
- Contracts never contain behavior.
- Domain never imports frameworks.
- Application owns orchestration.
- Infrastructure owns concrete integrations.
- Interface owns transport concerns.
- Store owns runtime state only.
- `module.py` wires dependencies only.
- `__init__.py` exports intentionally only.
- FastAPI does not own the application dependency graph.
