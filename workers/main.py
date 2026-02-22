"""Worker service - consumes from Kafka, deduplicates via Redis, stores in PostgreSQL."""
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from prometheus_client import Counter, start_http_server
from shared.config import KAFKA_TOPIC_RAW_JOBS, KAFKA_CONSUMER_GROUP
from shared.db import upsert_job, create_application
from shared.kafka_client import create_consumer
from shared.redis_client import get_redis, is_duplicate, mark_seen

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

JOBS_PROCESSED = Counter("smartapply_jobs_processed_total", "Jobs processed", ["source"])
JOBS_DEDUPED = Counter("smartapply_jobs_deduped_total", "Jobs deduplicated")
JOBS_STORED = Counter("smartapply_jobs_stored_total", "Jobs stored in DB")


def process_job(job: dict) -> None:
    redis_client = get_redis()
    if is_duplicate(redis_client, job):
        JOBS_DEDUPED.inc()
        return
    mark_seen(redis_client, job)
    job_id = upsert_job(job)
    if job_id:
        JOBS_STORED.inc()
        create_application(job_id, "pending")
    JOBS_PROCESSED.labels(source=job.get("source", "unknown")).inc()


def main():
    start_http_server(8002)
    consumer = create_consumer(KAFKA_TOPIC_RAW_JOBS, KAFKA_CONSUMER_GROUP)
    logger.info("Worker started, consuming from %s", KAFKA_TOPIC_RAW_JOBS)
    for message in consumer:
        try:
            job = message.value
            logger.info("Received job: %s from %s", job.get("title", "?"), job.get("source", "?"))
            process_job(job)
        except Exception as e:
            logger.exception("Error processing job: %s", e)


if __name__ == "__main__":
    main()
