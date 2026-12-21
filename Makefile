SERVICE_NAME := kidney_io

.PHONY: setup lint test start_db start_web start_worker

setup:
	@poetry install --no-root

lint:
	@poetry run flake8 $(SERVICE_NAME) --select=WPS

test:
	@poetry run pytest

start_db:
	docker compose up -d pg rabbitmq

start_web:
	@poetry run python -m $(SERVICE_NAME).web

start_worker:
	@poetry run python -m $(SERVICE_NAME).worker
