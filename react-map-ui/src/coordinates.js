export function mapClickToGoal({ clientX, clientY, rect, meters = 8 }) {
  const nx = (clientX - rect.left) / rect.width;
  const ny = (clientY - rect.top) / rect.height;
  return {
    x: Number(((nx - 0.5) * meters).toFixed(2)),
    y: Number(((0.5 - ny) * meters).toFixed(2)),
  };
}

export function goalToMarker(goal, meters = 8) {
  return {
    left: `${50 + (goal.x / meters) * 100}%`,
    top: `${50 - (goal.y / meters) * 100}%`,
  };
}
