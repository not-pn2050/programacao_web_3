FROM python:3.14-slim

WORKDIR /app

# O psycopg (versao 3) precisa da libpq do sistema para falar com o PostgreSQL.
RUN apt-get update && apt-get install -y --no-install-recommends libpq5 \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml poetry.lock* ./
RUN pip install poetry && poetry config virtualenvs.create false && poetry install --only main --no-root --no-interaction

COPY . .

CMD ["sh","-c", "alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
