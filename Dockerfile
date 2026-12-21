FROM python:3.14 AS requirements-builder

RUN mkdir build/
WORKDIR /build/

RUN pip install poetry poetry-plugin-export

COPY pyproject.toml poetry.lock /build/

RUN poetry export --without-hashes -f requirements.txt -o requirements.txt

FROM python:3.14

RUN mkdir app/
WORKDIR /app/

COPY --from=requirements-builder /build/requirements.txt /app/requirements.txt

ENV PYTHONFAULTHANDLER=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=off \
    PIP_DISABLE_PIP_VERSION_CHECK=on \
    PIP_DEFAULT_TIMEOUT=100

RUN pip install --no-cache-dir -r requirements.txt

COPY kidney_io /app/kidney_io

ENV SERVICE_NAME=kidney_io

CMD ["python", "-m", "kidney_io.web"]
