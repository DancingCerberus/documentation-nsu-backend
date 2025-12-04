FROM python:3.13-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir \
    fastapi \
    uvicorn \
    python-multipart \
    pillow \
    sqlalchemy \
    alembic \
    psycopg2-binary \
    pydantic

COPY . .

RUN mkdir -p alembic/versions

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

