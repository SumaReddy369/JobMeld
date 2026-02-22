FROM python:3.11-slim
WORKDIR /app
COPY scrapers/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY shared /app/shared
COPY scrapers /app/scrapers
ENV PYTHONPATH=/app
CMD ["python", "-m", "scrapers.main"]
