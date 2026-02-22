"""Redis client for deduplication."""
import hashlib
import logging

import redis

from shared.config import REDIS_URL, REDIS_DEDUP_KEY_PREFIX, REDIS_DEDUP_TTL

logger = logging.getLogger(__name__)


def get_redis() -> redis.Redis:
    return redis.from_url(REDIS_URL, decode_responses=True)


def _dedup_key(job: dict) -> str:
    """Generate deduplication key from job fields."""
    key_data = f"{job.get('source', '')}:{job.get('external_id', '')}:{job.get('url', '')}"
    h = hashlib.sha256(key_data.encode()).hexdigest()
    return f"{REDIS_DEDUP_KEY_PREFIX}{h}"


def is_duplicate(r: redis.Redis, job: dict) -> bool:
    """Check if job was already seen (Redis-based dedup)."""
    key = _dedup_key(job)
    return r.exists(key) > 0


def mark_seen(r: redis.Redis, job: dict) -> None:
    """Mark job as seen for deduplication."""
    key = _dedup_key(job)
    r.setex(key, REDIS_DEDUP_TTL, "1")
