up:
	docker-compose up -d

down:
	docker-compose down

restart:
	docker-compose down && docker-compose up -d

logs:
	docker-compose logs -f

ps:
	docker-compose ps

build:
	docker-compose build

test:
	pytest -v tests

test-cov:
	pytest --cov=etl_core --cov-report=term tests

format:
	black etl_core pipelines tests

lint:
	flake8 etl_core tests

.PHONY: up down restart logs ps build test test-cov lint