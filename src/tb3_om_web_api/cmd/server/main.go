package main

import (
	"log"
	"net/http"
	"time"

	"tb3_om_web_api/internal/api"
	"tb3_om_web_api/internal/config"
	"tb3_om_web_api/internal/ros"
)

func main() {
	cfg := config.Load()
	rosClient := ros.NewClient(ros.CLIServiceClient{Timeout: 4 * time.Second})
	server := api.NewServer(rosClient)

	log.Printf("tb3_om_web_api listening on %s", cfg.Addr)
	log.Fatal(http.ListenAndServe(cfg.Addr, server.Routes()))
}
