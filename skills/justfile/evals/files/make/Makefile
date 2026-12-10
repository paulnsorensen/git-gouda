.PHONY: test lint run

-include .env

APP := server
VERSION := $(shell git describe --tags)

test:
	go test ./...

lint:
	golangci-lint run

run:
	go run -ldflags "-X main.version=$(VERSION)" ./cmd/$(APP)
