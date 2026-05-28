package ros

import (
	"context"
	"os/exec"
	"time"
)

type CLIServiceClient struct {
	Timeout time.Duration
}

func (c CLIServiceClient) Call(ctx context.Context, name string, typ string, payload string) (string, error) {
	timeout := c.Timeout
	if timeout == 0 {
		timeout = 4 * time.Second
	}
	ctx, cancel := context.WithTimeout(ctx, timeout)
	defer cancel()
	cmd := exec.CommandContext(ctx, "ros2", "service", "call", name, typ, payload)
	out, err := cmd.CombinedOutput()
	return string(out), err
}
