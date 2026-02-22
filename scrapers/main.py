"""Scraper service - produces raw job listings to Kafka."""
import logging
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from prometheus_client import Counter, start_http_server
from shared.config import KAFKA_TOPIC_RAW_JOBS
from shared.kafka_client import create_producer, produce_raw_job

from scrapers.sources.indeed import scrape_indeed_mock
from scrapers.sources.linkedin import scrape_linkedin_mock

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

JOBS_SCRAPED = Counter("smartapply_jobs_scraped_total", "Total jobs scraped", ["source"])
SCRAPE_ERRORS = Counter("smartapply_scrape_errors_total", "Scrape errors", ["source"])


def run_scrapers(producer):
    """Run all scrapers and produce to Kafka."""
    sources = [
        ("indeed", scrape_indeed_mock),
        ("linkedin", scrape_linkedin_mock),
    ]
    for source_name, scrape_fn in sources:
        try:
            jobs = scrape_fn()
            for job in jobs:
                job["source"] = source_name
                produce_raw_job(producer, job)
                JOBS_SCRAPED.labels(source=source_name).inc()
            logger.info("Scraped %d jobs from %s", len(jobs), source_name)
        except Exception as e:
            logger.exception("Scrape failed for %s: %s", source_name, e)
            SCRAPE_ERRORS.labels(source=source_name).inc()


def main():
    start_http_server(8001)
    producer = create_producer()
    logger.info("Scraper started, producing to %s", KAFKA_TOPIC_RAW_JOBS)
    while True:
        run_scrapers(producer)
        time.sleep(60)


if __name__ == "__main__":
    main()
