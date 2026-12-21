# kidney-io

A minimal Python 3.14 async microservice skeleton built with [FastAPI](https://fastapi.tiangolo.com/), [Uvicorn](https://www.uvicorn.org/), [aio-pika](https://aio-pika.readthedocs.io/) (RabbitMQ), and [aiopg](https://aiopg.readthedocs.io/) (PostgreSQL).

## Project Structure

```text
kidney_io/
├── web.py          # FastAPI HTTP service (GET /analis/{analis_id})
├── worker.py       # RabbitMQ publisher (topic exchange `group`)
├── send.py         # RabbitMQ publisher (fanout exchange `group`)
└── repository/     # Database repository package
tests/              # pytest test suite
```

## Requirements

- Python 3.14+
- [Poetry](https://python-poetry.org/) 2.x
- Docker & Docker Compose (optional, for local PostgreSQL and RabbitMQ)

## Setup

```bash
make setup
```

## Running Locally

Start backing services (PostgreSQL and RabbitMQ):

```bash
make start_db
```

Start the FastAPI web server on `http://0.0.0.0:8000`:

```bash
make start_web
```

Start the RabbitMQ topic publisher worker:

```bash
make start_worker
```

Or run the fanout publisher directly:

```bash
poetry run python -m kidney_io.send
```

## Linting & Testing

Run the `wemake-python-styleguide` linter:

```bash
make lint
```

Run the test suite:

```bash
make test
```

## License

See [LICENSE](LICENSE).
