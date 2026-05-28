.PHONY: up down exec build bootstrap clean install-deps test configure-ide

up:
	@bash ../../scripts/host/compose-up

down:
	@bash ../../scripts/host/compose-down

exec:
	@bash ../../scripts/host/exec

build bootstrap clean install-deps test configure-ide:
	@bash ../../scripts/host/in-container $@
