package main

import (
	"context"
	"encoding/json"
	"fmt"
	"log"
	"net/http"
	"os"
	"os/exec"
	"strings"
	"time"

	"github.com/gorilla/websocket"
)

type modeRequest struct {
	Mode string `json:"mode"`
}

type missionRequest struct {
	X     float64 `json:"x"`
	Y     float64 `json:"y"`
	YawW  float64 `json:"yaw_w"`
	Frame string  `json:"frame"`
}

var upgrader = websocket.Upgrader{CheckOrigin: func(r *http.Request) bool { return true }}

func main() {
	mux := http.NewServeMux()
	mux.HandleFunc("/mode", modeHandler)
	mux.HandleFunc("/missions", missionsHandler)
	mux.HandleFunc("/missions/current", currentMissionHandler)
	mux.HandleFunc("/stream", streamHandler)

	addr := env("TB3_OM_API_ADDR", ":8080")
	log.Printf("tb3_om_web_api listening on %s", addr)
	log.Fatal(http.ListenAndServe(addr, cors(mux)))
}

func modeHandler(w http.ResponseWriter, r *http.Request) {
	switch r.Method {
	case http.MethodGet:
		out, err := rosService("/cmd_mux/get_mode", "tb3_om_interfaces/srv/GetMode", "{}")
		writeResult(w, out, err)
	case http.MethodPost:
		var req modeRequest
		if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
			http.Error(w, err.Error(), http.StatusBadRequest)
			return
		}
		out, err := rosService("/cmd_mux/set_mode", "tb3_om_interfaces/srv/SetMode", fmt.Sprintf("{mode: %q}", strings.ToUpper(req.Mode)))
		writeResult(w, out, err)
	default:
		w.WriteHeader(http.StatusMethodNotAllowed)
	}
}

func missionsHandler(w http.ResponseWriter, r *http.Request) {
	if r.Method != http.MethodPost {
		w.WriteHeader(http.StatusMethodNotAllowed)
		return
	}
	var req missionRequest
	if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
		http.Error(w, err.Error(), http.StatusBadRequest)
		return
	}
	if req.Frame == "" {
		req.Frame = "map"
	}
	if req.YawW == 0 {
		req.YawW = 1
	}
	payload := fmt.Sprintf("{goal: {header: {frame_id: %q}, pose: {position: {x: %.4f, y: %.4f, z: 0.0}, orientation: {x: 0.0, y: 0.0, z: 0.0, w: %.4f}}}}", req.Frame, req.X, req.Y, req.YawW)
	out, err := rosService("/mission/create", "tb3_om_interfaces/srv/CreateMission", payload)
	writeResult(w, out, err)
}

func currentMissionHandler(w http.ResponseWriter, r *http.Request) {
	switch r.Method {
	case http.MethodGet:
		out, err := rosService("/mission/status", "tb3_om_interfaces/srv/MissionStatus", "{}")
		writeResult(w, out, err)
	case http.MethodDelete:
		out, err := rosService("/mission/cancel", "tb3_om_interfaces/srv/CancelMission", "{}")
		writeResult(w, out, err)
	default:
		w.WriteHeader(http.StatusMethodNotAllowed)
	}
}

func streamHandler(w http.ResponseWriter, r *http.Request) {
	conn, err := upgrader.Upgrade(w, r, nil)
	if err != nil {
		return
	}
	defer conn.Close()
	ticker := time.NewTicker(time.Second)
	defer ticker.Stop()
	for range ticker.C {
		status, _ := rosService("/mission/status", "tb3_om_interfaces/srv/MissionStatus", "{}")
		mode, _ := rosService("/cmd_mux/get_mode", "tb3_om_interfaces/srv/GetMode", "{}")
		msg := map[string]string{"mode": mode, "mission": status}
		if err := conn.WriteJSON(msg); err != nil {
			return
		}
	}
}

func rosService(name, typ, payload string) (string, error) {
	ctx, cancel := context.WithTimeout(context.Background(), 4*time.Second)
	defer cancel()
	cmd := exec.CommandContext(ctx, "ros2", "service", "call", name, typ, payload)
	out, err := cmd.CombinedOutput()
	return string(out), err
}

func writeResult(w http.ResponseWriter, out string, err error) {
	w.Header().Set("Content-Type", "application/json")
	if err != nil {
		w.WriteHeader(http.StatusBadGateway)
	}
	_ = json.NewEncoder(w).Encode(map[string]string{"output": out})
}

func cors(next http.Handler) http.Handler {
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Access-Control-Allow-Origin", "*")
		w.Header().Set("Access-Control-Allow-Headers", "Content-Type")
		w.Header().Set("Access-Control-Allow-Methods", "GET,POST,DELETE,OPTIONS")
		if r.Method == http.MethodOptions {
			return
		}
		next.ServeHTTP(w, r)
	})
}

func env(key, fallback string) string {
	if value := os.Getenv(key); value != "" {
		return value
	}
	return fallback
}
