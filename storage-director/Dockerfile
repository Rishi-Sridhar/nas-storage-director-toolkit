FROM python:3.12-slim
WORKDIR /app
COPY src /app/src
COPY requirements.txt /app/requirements.txt
CMD ["python", "-c", "from src.observability import health_summary; print('reference engine ready')"]
