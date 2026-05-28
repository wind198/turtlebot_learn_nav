package api

import (
	"context"
	"encoding/json"
	"fmt"
	"math"
	"net/http"
	"strings"
	"time"

	"github.com/gorilla/websocket"
	"tb3_om_web_api/internal/ros"
)

type Server struct {
	ros      ros.Client
	upgrader websocket.Upgrader
}

type modeRequest struct {
	Mode string `json:"mode"`
}

type missionRequest struct {
	X     float64 `json:"x"`
	Y     float64 `json:"y"`
	YawW  float64 `json:"yaw_w"`
	Frame string  `json:"frame"`
}

type apiResponse struct {
	OK     bool   `json:"ok"`
	Output string `json:"output,omitempty"`
	Error  string `json:"error,omitempty"`
}

func NewServer(rosClient ros.Client) *Server {
	return &Server{
		ros:      rosClient,
		upgrader: websocket.Upgrader{CheckOrigin: func(r *http.Request) bool { return true }},
	}
}

func (s *Server) Routes() http.Handler {
	mux := http.NewServeMux()
	mux.HandleFunc("/healthz", s.healthHandler)
	mux.HandleFunc("/mode", s.modeHandler)
	mux.HandleFunc("/missions", s.missionsHandler)
	mux.HandleFunc("/missions/current", s.currentMissionHandler)
	mux.HandleFunc("/stream", s.streamHandler)
	return cors(mux)
}

func (s *Server) healthHandler(w http.ResponseWriter, _ *http.Request) {
	writeJSON(w, http.StatusOK, apiResponse{OK: true, Output: "ok"})
}

func (s *Server) modeHandler(w http.ResponseWriter, r *http.Request) {
	switch r.Method {
	case http.MethodGet:
		out, err := s.ros.GetMode(r.Context())
		writeROSResult(w, out, err)
	case http.MethodPost:
		var req modeRequest
		if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
			writeJSON(w, http.StatusBadRequest, apiResponse{OK: false, Error: err.Error()})
			return
		}
		mode := strings.ToUpper(strings.TrimSpace(req.Mode))
		if mode != "MANUAL" && mode != "ADAS" && mode != "E_STOP" {
			writeJSON(w, http.StatusBadRequest, apiResponse{OK: false, Error: "invalid mode"})
			return
		}
		out, err := s.ros.SetMode(r.Context(), mode)
		writeROSResult(w, out, err)
	default:
		w.WriteHeader(http.StatusMethodNotAllowed)
	}
}

func (s *Server) missionsHandler(w http.ResponseWriter, r *http.Request) {
	if r.Method != http.MethodPost {
		w.WriteHeader(http.StatusMethodNotAllowed)
		return
	}
	var req missionRequest
	if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
		writeJSON(w, http.StatusBadRequest, apiResponse{OK: false, Error: err.Error()})
		return
	}
	payload, err := missionPayload(req)
	if err != nil {
		writeJSON(w, http.StatusBadRequest, apiResponse{OK: false, Error: err.Error()})
		return
	}
	out, err := s.ros.CreateMission(r.Context(), payload)
	writeROSResult(w, out, err)
}

func (s *Server) currentMissionHandler(w http.ResponseWriter, r *http.Request) {
	switch r.Method {
	case http.MethodGet:
		out, err := s.ros.MissionStatus(r.Context())
		writeROSResult(w, out, err)
	case http.MethodDelete:
		out, err := s.ros.CancelMission(r.Context())
		writeROSResult(w, out, err)
	default:
		w.WriteHeader(http.StatusMethodNotAllowed)
	}
}

func (s *Server) streamHandler(w http.ResponseWriter, r *http.Request) {
	conn, err := s.upgrader.Upgrade(w, r, nil)
	if err != nil {
		return
	}
	defer conn.Close()
	ticker := time.NewTicker(time.Second)
	defer ticker.Stop()
	for range ticker.C {
		ctx, cancel := context.WithTimeout(r.Context(), 4*time.Second)
		status, statusErr := s.ros.MissionStatus(ctx)
		mode, modeErr := s.ros.GetMode(ctx)
		cancel()
		msg := map[string]string{"mode": mode, "mission": status}
		if statusErr != nil {
			msg["mission_error"] = statusErr.Error()
		}
		if modeErr != nil {
			msg["mode_error"] = modeErr.Error()
		}
		if err := conn.WriteJSON(msg); err != nil {
			return
		}
	}
}

func missionPayload(req missionRequest) (string, error) {
	if req.Frame == "" {
		req.Frame = "map"
	}
	if req.YawW == 0 {
		req.YawW = 1
	}
	if !isFinite(req.X) || !isFinite(req.Y) || !isFinite(req.YawW) {
		return "", fmt.Errorf("mission contains non-finite values")
	}
	return fmt.Sprintf("{goal: {header: {frame_id: %q}, pose: {position: {x: %.4f, y: %.4f, z: 0.0}, orientation: {x: 0.0, y: 0.0, z: 0.0, w: %.4f}}}}", req.Frame, req.X, req.Y, req.YawW), nil
}

func isFinite(value float64) bool {
	return !math.IsNaN(value) && !math.IsInf(value, 0)
}

func writeROSResult(w http.ResponseWriter, out string, err error) {
	if err != nil {
		writeJSON(w, http.StatusBadGateway, apiResponse{OK: false, Output: out, Error: err.Error()})
		return
	}
	writeJSON(w, http.StatusOK, apiResponse{OK: true, Output: out})
}

func writeJSON(w http.ResponseWriter, status int, value any) {
	w.Header().Set("Content-Type", "application/json")
	w.WriteHeader(status)
	_ = json.NewEncoder(w).Encode(value)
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
