"""Configuration for SmartApply pipeline."""
import os

KAFKA_BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP", "localhost:9092")
KAFKA_TOPIC_RAW_JOBS = os.getenv("KAFKA_TOPIC_RAW_JOBS", "raw-jobs")
KAFKA_CONSUMER_GROUP = os.getenv("KAFKA_CONSUMER_GROUP", "job-processor")
KAFKA_TOPIC_PROCESSED_JOBS = os.getenv("KAFKA_TOPIC_PROCESSED_JOBS", "processed-jobs")

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
REDIS_DEDUP_KEY_PREFIX = "smartapply:dedup:"
REDIS_DEDUP_TTL = 86400 * 30  # 30 days

POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
POSTGRES_PORT = int(os.getenv("POSTGRES_PORT", "5432"))
POSTGRES_USER = os.getenv("POSTGRES_USER", "smartapply")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "smartapply")
POSTGRES_DB = os.getenv("POSTGRES_DB", "smartapply")

DATABASE_URL = (
    f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}"
    f"@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
)
