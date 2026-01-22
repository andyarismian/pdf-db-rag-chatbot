# Makefile for PDF Chat RAG Application

.PHONY: help install build up down logs clean test lint format

help:
	@echo "PDF Chat RAG - Make Commands"
	@echo ""
	@echo "Available commands:"
	@echo "  make install      - Install all dependencies"
	@echo "  make build        - Build Docker images"
	@echo "  make up           - Start all services with Docker Compose"
	@echo "  make down         - Stop all services"
	@echo "  make logs         - View service logs"
	@echo "  make test         - Run tests"
	@echo "  make lint         - Run linting"
	@echo "  make format       - Format code"
	@echo "  make clean        - Clean up containers and volumes"

install:
	@echo "Installing backend dependencies..."
	cd backend && pip install -r requirements.txt
	@echo "Installing frontend dependencies..."
	cd frontend && npm install

build:
	@echo "Building Docker images..."
	docker-compose -f backend/docker-compose.yml build
	docker-compose -f frontend/docker-compose.yml build

up:
	@echo "Starting services..."
	docker-compose -f backend/docker-compose.yml up -d
	docker-compose -f frontend/docker-compose.yml up -d
	@echo "Services started!"
	@echo "Frontend: http://localhost:3000"
	@echo "Backend API: http://localhost:8000"
	@echo "API Docs: http://localhost:8000/docs"

down:
	@echo "Stopping services..."
	docker-compose -f backend/docker-compose.yml down
	docker-compose -f frontend/docker-compose.yml down

logs:
	docker-compose -f backend/docker-compose.yml logs -f

test:
	@echo "Running backend tests..."
	cd backend && pytest
	@echo "Running frontend tests..."
	cd frontend && npm run test

lint:
	@echo "Linting backend..."
	cd backend && flake8 app
	@echo "Linting frontend..."
	cd frontend && npm run lint

format:
	@echo "Formatting backend code..."
	cd backend && black app
	@echo "Formatting frontend code..."
	cd frontend && npm run lint -- --fix

clean:
	@echo "Cleaning up..."
	docker-compose -f backend/docker-compose.yml down -v
	docker-compose -f frontend/docker-compose.yml down -v
	rm -rf backend/venv
	rm -rf frontend/node_modules

.DEFAULT_GOAL := help
