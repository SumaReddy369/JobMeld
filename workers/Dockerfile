FROM python:3.11-slim
WORKDIR /app
COPY workers/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY shared /app/shared
COPY workers /app/workers
ENV PYTHONPATH=/app
CMD ["python", "-m", "workers.main"]
