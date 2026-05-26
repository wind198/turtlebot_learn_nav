import React, { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import { Crosshair, Hand, Octagon, Route, X } from "lucide-react";
import "./styles.css";

const API = import.meta.env.VITE_TB3_OM_API ?? "http://localhost:8080";

function App() {
  const [goal, setGoal] = useState({ x: 1.0, y: 0.0 });
  const [mode, setModeText] = useState("");
  const [mission, setMission] = useState("");

  useEffect(() => {
    const ws = new WebSocket(API.replace("http", "ws") + "/stream");
    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);
      setModeText(data.mode || "");
      setMission(data.mission || "");
    };
    return () => ws.close();
  }, []);

  async function setMode(nextMode) {
    await fetch(`${API}/mode`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ mode: nextMode }),
    });
  }

  async function sendGoal() {
    await setMode("ADAS");
    await fetch(`${API}/missions`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ x: goal.x, y: goal.y, yaw_w: 1, frame: "map" }),
    });
  }

  async function cancelGoal() {
    await fetch(`${API}/missions/current`, { method: "DELETE" });
  }

  function chooseGoal(event) {
    const rect = event.currentTarget.getBoundingClientRect();
    const nx = (event.clientX - rect.left) / rect.width;
    const ny = (event.clientY - rect.top) / rect.height;
    setGoal({ x: Number(((nx - 0.5) * 8).toFixed(2)), y: Number(((0.5 - ny) * 8).toFixed(2)) });
  }

  const markerStyle = {
    left: `${50 + (goal.x / 8) * 100}%`,
    top: `${50 - (goal.y / 8) * 100}%`,
  };

  return (
    <main>
      <section className="toolbar">
        <button onClick={() => setMode("MANUAL")} title="Manual mode"><Hand /> Manual</button>
        <button onClick={sendGoal} title="ADAS destination"><Route /> ADAS</button>
        <button onClick={() => setMode("E_STOP")} title="Emergency stop"><Octagon /> Stop</button>
        <button onClick={cancelGoal} title="Cancel mission"><X /> Cancel</button>
      </section>
      <section className="map" onClick={chooseGoal}>
        <div className="grid" />
        <div className="origin">0,0</div>
        <div className="goal" style={markerStyle}><Crosshair /></div>
      </section>
      <section className="status">
        <span>Goal: {goal.x}, {goal.y}</span>
        <span>Mode: {mode || "waiting"}</span>
        <span>Mission: {mission || "waiting"}</span>
      </section>
    </main>
  );
}

createRoot(document.getElementById("root")).render(<App />);
