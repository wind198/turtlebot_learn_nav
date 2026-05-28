package config

import "os"

type Config struct {
	Addr string
}

func Load() Config {
	return Config{Addr: env("TB3_OM_API_ADDR", ":8080")}
}

func env(key, fallback string) string {
	if value := os.Getenv(key); value != "" {
		return value
	}
	return fallback
}
