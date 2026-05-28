import math


def validate_goal_fields(*, frame_id: str, x: float, y: float, z: float, qx: float, qy: float, qz: float, qw: float) -> tuple[bool, str]:
    if not frame_id:
        return False, "goal frame_id is required"
    values = [x, y, z, qx, qy, qz, qw]
    if not all(math.isfinite(value) for value in values):
        return False, "goal contains non-finite values"
    norm = math.sqrt(qx * qx + qy * qy + qz * qz + qw * qw)
    if norm < 1e-6:
        return False, "goal orientation quaternion is zero"
    return True, "valid"
