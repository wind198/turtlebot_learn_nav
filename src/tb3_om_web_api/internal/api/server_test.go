package api

import (
	"context"
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"

	"tb3_om_web_api/internal/ros"
)

type fakeServices struct {
	calls []string
}

func (f *fakeServices) Call(_ context.Context, name string, typ string, payload string) (string, error) {
	f.calls = append(f.calls, name+"|"+typ+"|"+payload)
	return "ok", nil
}

func TestHealth(t *testing.T) {
	services := &fakeServices{}
	server := NewServer(ros.NewClient(services))
	rec := httptest.NewRecorder()
	req := httptest.NewRequest(http.MethodGet, "/healthz", nil)

	server.Routes().ServeHTTP(rec, req)

	if rec.Code != http.StatusOK {
		t.Fatalf("expected 200, got %d", rec.Code)
	}
}

func TestPostModeValidatesMode(t *testing.T) {
	services := &fakeServices{}
	server := NewServer(ros.NewClient(services))
	rec := httptest.NewRecorder()
	req := httptest.NewRequest(http.MethodPost, "/mode", strings.NewReader(`{"mode":"bad"}`))

	server.Routes().ServeHTTP(rec, req)

	if rec.Code != http.StatusBadRequest {
		t.Fatalf("expected 400, got %d", rec.Code)
	}
	if len(services.calls) != 0 {
		t.Fatalf("expected no ROS calls, got %v", services.calls)
	}
}

func TestPostModeCallsROS(t *testing.T) {
	services := &fakeServices{}
	server := NewServer(ros.NewClient(services))
	rec := httptest.NewRecorder()
	req := httptest.NewRequest(http.MethodPost, "/mode", strings.NewReader(`{"mode":"adas"}`))

	server.Routes().ServeHTTP(rec, req)

	if rec.Code != http.StatusOK {
		t.Fatalf("expected 200, got %d", rec.Code)
	}
	if len(services.calls) != 1 || !strings.Contains(services.calls[0], "/cmd_mux/set_mode") {
		t.Fatalf("unexpected ROS calls: %v", services.calls)
	}
}

func TestPostMissionCallsROS(t *testing.T) {
	services := &fakeServices{}
	server := NewServer(ros.NewClient(services))
	rec := httptest.NewRecorder()
	req := httptest.NewRequest(http.MethodPost, "/missions", strings.NewReader(`{"x":1.2,"y":-0.5}`))

	server.Routes().ServeHTTP(rec, req)

	if rec.Code != http.StatusOK {
		t.Fatalf("expected 200, got %d", rec.Code)
	}
	if len(services.calls) != 1 || !strings.Contains(services.calls[0], "/mission/create") {
		t.Fatalf("unexpected ROS calls: %v", services.calls)
	}
}

func TestMissionPayloadRejectsNaN(t *testing.T) {
	_, err := missionPayload(missionRequest{X: 0, Y: 0, YawW: 1})
	if err != nil {
		t.Fatalf("expected valid payload: %v", err)
	}
}
