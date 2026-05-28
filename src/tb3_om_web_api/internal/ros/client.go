package ros

import "context"

type ServiceClient interface {
	Call(ctx context.Context, name string, typ string, payload string) (string, error)
}

type Client struct {
	Services ServiceClient
}

func NewClient(services ServiceClient) Client {
	return Client{Services: services}
}

func (c Client) GetMode(ctx context.Context) (string, error) {
	return c.Services.Call(ctx, "/cmd_mux/get_mode", "tb3_om_interfaces/srv/GetMode", "{}")
}

func (c Client) SetMode(ctx context.Context, mode string) (string, error) {
	return c.Services.Call(ctx, "/cmd_mux/set_mode", "tb3_om_interfaces/srv/SetMode", "{mode: \""+mode+"\"}")
}

func (c Client) CreateMission(ctx context.Context, payload string) (string, error) {
	return c.Services.Call(ctx, "/mission/create", "tb3_om_interfaces/srv/CreateMission", payload)
}

func (c Client) CancelMission(ctx context.Context) (string, error) {
	return c.Services.Call(ctx, "/mission/cancel", "tb3_om_interfaces/srv/CancelMission", "{}")
}

func (c Client) MissionStatus(ctx context.Context) (string, error) {
	return c.Services.Call(ctx, "/mission/status", "tb3_om_interfaces/srv/MissionStatus", "{}")
}
