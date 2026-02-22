"""Kafka producer and consumer utilities."""
import json
import logging
from typing import Callable

from kafka import KafkaProducer, KafkaConsumer

from shared.config import KAFKA_BOOTSTRAP, KAFKA_TOPIC_RAW_JOBS

logger = logging.getLogger(__name__)


def create_producer() -> KafkaProducer:
    return KafkaProducer(
        bootstrap_servers=KAFKA_BOOTSTRAP,
        value_serializer=lambda v: json.dumps(v).encode("utf-8"),
        acks="all",
        retries=3,
    )


def produce_raw_job(producer: KafkaProducer, job: dict) -> None:
    producer.send(KAFKA_TOPIC_RAW_JOBS, value=job)
    producer.flush()


def create_consumer(
    topic: str,
    group_id: str,
    auto_offset_reset: str = "earliest",
) -> KafkaConsumer:
    return KafkaConsumer(
        topic,
        bootstrap_servers=KAFKA_BOOTSTRAP,
        group_id=group_id,
        auto_offset_reset=auto_offset_reset,
        value_deserializer=lambda m: json.loads(m.decode("utf-8")),
        enable_auto_commit=True,
    )


def consume_raw_jobs(
    callback: Callable[[dict], None],
    group_id: str = "job-processor",
) -> None:
    consumer = create_consumer(KAFKA_TOPIC_RAW_JOBS, group_id)
    for message in consumer:
        try:
            callback(message.value)
        except Exception as e:
            logger.exception("Error processing message: %s", e)
