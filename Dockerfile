FROM python:3.12.10-alpine3.21

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

RUN apk update --no-cache && \
    apk add uv --no-cache

WORKDIR /app

COPY pyproject.toml README.md ./

RUN uv pip install --system --no-cache .

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
