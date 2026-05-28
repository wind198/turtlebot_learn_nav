import React, { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import { Crosshair, Hand, Octagon, Route, X } from "lucide-react";
import { createApiClient } from "./apiClient";
import { goalToMarker, mapClickToGoal } from "./coordinates";
import "./styles.css";

const API = import.meta.env.VITE_TB3_OM_API ?? "http://localhost:8080";
const client = createApiClient(API);

function App() {
  const [goal, setGoal] = useState({ x: 1.0, y: 0.0 });
  const [mode, setModeText] = useState("");
  const [mission, setMission] = useState("");
  const [error, setError] = useState("");

  useEffect(() => {
    const ws = new WebSocket(client.streamUrl());
    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);
      setModeText(data.mode || "");
      setMission(data.mission || "");
      setError(data.mode_error || data.mission_error || "");
    };
    ws.onerror = () => setError("stream disconnected");
    return () => ws.close();
  }, []);

  async function setMode(nextMode) {
    setError("");
    try {
      await client.setMode(nextMode);
    } catch (err) {
      setError(err.message);
    }
  }

  async function sendGoal() {
    setError("");
    try {
      await client.setMode("ADAS");
      await client.createMission({ x: goal.x, y: goal.y, yaw_w: 1, frame: "map" });
    } catch (err) {
      setError(err.message);
    }
  }

  async function cancelGoal() {
    setError("");
    try {
      await client.cancelMission();
    } catch (err) {
      setError(err.message);
    }
  }

  function chooseGoal(event) {
    const rect = event.currentTarget.getBoundingClientRect();
    setGoal(mapClickToGoal({ clientX: event.clientX, clientY: event.clientY, rect }));
  }

  const markerStyle = goalToMarker(goal);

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
        {error ? <span className="error">Error: {error}</span> : null}
      </section>
    </main>
  );
}

createRoot(document.getElementById("root")).render(<App />);
