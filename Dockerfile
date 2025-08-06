# Dockerfile

FROM python:3.9-slim

WORKDIR /app
COPY . /app

RUN pip install --no-cache-dir -r requirements.txt

CMD ["hypercorn", "app.main:app", "--config", "hypercorn_config.toml"]
