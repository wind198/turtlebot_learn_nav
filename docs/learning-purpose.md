> High-level learning roadmap. Technical detail is reference only—not source of truth.

# TurtleBot3 + OpenManipulator-X — Learning Roadmap (https://github.com/osrf/gazebo_models)

## 0. Setup baseline

**Goal:** Clean ROS 2 Humble workspace.

**Learn:**

- ROS 2 nodes, topics, services, actions
- `colcon`
- Launch files
- Parameters
- TF basics

**Deliverable:**

```bash
ros2 topic list
ros2 node list
ros2 run tf2_tools view_frames
```

---

## 1. Learn TurtleBot3 alone

**Goal:** Understand mobile robot fundamentals.

**Tasks:**

- Launch TurtleBot3 in Gazebo
- Drive with teleop
- Inspect `/cmd_vel`, `/odom`, `/scan`
- Visualize robot in RViz2

**Learn:**

- Differential drive
- LiDAR
- Odometry
- Robot footprint
- TF tree: `map` → `odom` → `base_link`

---

## 2. Learn Nav2

**Goal:** Make TurtleBot3 autonomously navigate.

**Tasks:**

- Create/save a map using SLAM
- Localize with AMCL
- Send navigation goals from RViz2
- Tune costmaps and planners

**Learn:**

- Global planner
- Local controller
- Costmaps
- Behavior trees
- Lifecycle nodes

**Deliverable:** TurtleBot3 moves from point A to B in Gazebo without collision.

---

## 3. Learn OpenManipulator-X alone

**Goal:** Understand arm motion.

**Tasks:**

- Launch arm model in RViz2
- Inspect joints
- Move joints manually
- Run MoveIt2 planning demo

**Learn:**

- URDF/Xacro
- Joints/links
- Joint states
- Forward kinematics
- Inverse kinematics
- Planning scene

**Deliverable:** Arm plans and executes motion in RViz2 using MoveIt2.

---

## 4. Learn ros2_control

**Goal:** Understand how simulation/control connects.

**Tasks:**

- Inspect controllers
- Load/unload controllers
- Check joint trajectory controller
- Check diff-drive controller

**Learn:**

- Controller manager
- Hardware interfaces
- Trajectory controllers
- Velocity controllers

**Important commands:**

```bash
ros2 control list_controllers
ros2 control list_hardware_interfaces
```

---

## 5. Combine TurtleBot3 + OpenManipulator-X

**Goal:** One robot model with base + arm.

**Tasks:**

- Merge URDF/Xacro
- Verify TF tree
- Verify joint states
- Spawn full robot in Gazebo
- Visualize full model in RViz2

**Target TF concept:**

```text
map
└── odom
    └── base_footprint
        └── base_link
            └── manipulator links
                └── gripper
```

**Deliverable:** Full mobile manipulator appears correctly in Gazebo and RViz2.

---

## 6. Run Nav2 with the arm attached

**Goal:** Navigate while carrying arm model.

**Tasks:**

- Update robot footprint
- Update collision model
- Ensure arm does not break Nav2 TF
- Send goals in RViz2

**Learn:**

- Footprint tuning
- Robot radius
- Static transforms
- Sensor frames
- Collision geometry

**Deliverable:** Mobile base navigates with arm mounted.

---

## 7. Run MoveIt2 with the mobile manipulator

**Goal:** Plan arm motion on the robot.

**Tasks:**

- Create MoveIt config
- Define planning group: `arm`
- Define end-effector group: `gripper`
- Test IK
- Test collision checking

**Learn:**

- SRDF
- Planning groups
- Kinematics plugins
- Collision matrix
- Planning scene

**Deliverable:** Arm plans while mounted on TurtleBot3.

---

## 8. Integrate Nav2 + MoveIt2 behavior

**Goal:** Mobile manipulation workflow.

**Basic task pipeline:**

1. Navigate near object
2. Stop base
3. Move arm to pre-grasp pose
4. Close gripper
5. Lift object
6. Navigate to drop zone
7. Place object

**Learn:**

- ROS 2 actions
- Sequencing
- Behavior trees
- Task-level planning
- Failure recovery

---

## 9. Analyze/debug like an engineer

**Always check:**

```bash
ros2 topic echo /tf
ros2 topic echo /joint_states
ros2 topic hz /scan
ros2 topic hz /odom
ros2 control list_controllers
ros2 run tf2_tools view_frames
```

**Common failure areas:**

- Broken TF tree
- Wrong frame names
- Missing joint states
- Bad collision geometry
- Incorrect controller config
- Nav2 costmap not matching robot footprint
- MoveIt planning group misconfigured

---

## 10. Suggested project milestones

| Milestone | Result |
|-----------|--------|
| M1 | TurtleBot3 teleop works |
| M2 | TurtleBot3 Nav2 works |
| M3 | OpenManipulator-X MoveIt2 works |
| M4 | Combined URDF works |
| M5 | Combined Gazebo simulation works |
| M6 | Nav2 works with arm mounted |
| M7 | MoveIt2 works with arm mounted |
| M8 | Pick-and-place demo |

---

## Recommended order

1. ROS 2 basics
2. TurtleBot3 simulation
3. RViz2 + TF
4. Nav2
5. OpenManipulator-X
6. MoveIt2
7. `ros2_control`
8. Combined robot
9. Mobile manipulation demo
