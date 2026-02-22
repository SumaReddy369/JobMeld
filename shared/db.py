"""PostgreSQL database operations."""
import logging
from contextlib import contextmanager
from typing import Optional

import psycopg2
from psycopg2.extras import RealDictCursor, Json

from shared.config import DATABASE_URL

logger = logging.getLogger(__name__)


@contextmanager
def get_connection():
    conn = psycopg2.connect(DATABASE_URL)
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def upsert_job(job: dict) -> Optional[str]:
    """Insert or update job listing. Returns job id."""
    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(
                """
                INSERT INTO job_listings (external_id, source, title, company, location, url, description, posted_at, raw_data)
                VALUES (%(external_id)s, %(source)s, %(title)s, %(company)s, %(location)s, %(url)s, %(description)s, %(posted_at)s, %(raw_data)s)
                ON CONFLICT (external_id) DO UPDATE SET
                    updated_at = NOW(),
                    title = EXCLUDED.title,
                    company = EXCLUDED.company,
                    location = EXCLUDED.location,
                    description = EXCLUDED.description,
                    raw_data = EXCLUDED.raw_data
                RETURNING id
                """,
                {
                    "external_id": job.get("external_id", ""),
                    "source": job.get("source", "unknown"),
                    "title": job.get("title", ""),
                    "company": job.get("company", ""),
                    "location": job.get("location", ""),
                    "url": job.get("url", ""),
                    "description": job.get("description", ""),
                    "posted_at": job.get("posted_at"),
                    "raw_data": Json(job),
                },
            )
            row = cur.fetchone()
            return str(row["id"]) if row else None


def create_application(job_listing_id: str, status: str = "pending") -> Optional[str]:
    """Create application record."""
    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(
                """
                INSERT INTO applications (job_listing_id, status)
                VALUES (%s, %s)
                RETURNING id
                """,
                (job_listing_id, status),
            )
            row = cur.fetchone()
            return str(row["id"]) if row else None


def get_application_stats() -> dict:
    """Get application success/pending counts for metrics."""
    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(
                """
                SELECT status, COUNT(*) as count
                FROM applications
                GROUP BY status
                """
            )
            rows = cur.fetchall()
            return {r["status"]: r["count"] for r in rows}
