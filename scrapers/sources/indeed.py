"""Indeed job scraper - mock implementation for demo."""
import uuid
from datetime import datetime, timedelta


def scrape_indeed_mock():
    """Mock Indeed scraper - returns sample job listings."""
    return [
        {
            "external_id": f"indeed-{uuid.uuid4().hex[:12]}",
            "title": "Senior Software Engineer",
            "company": "TechCorp Inc",
            "location": "San Francisco, CA",
            "url": "https://indeed.com/viewjob?jk=abc123",
            "description": "Build scalable systems with Python and Go.",
            "posted_at": (datetime.utcnow() - timedelta(days=1)).isoformat(),
        },
        {
            "external_id": f"indeed-{uuid.uuid4().hex[:12]}",
            "title": "Backend Developer",
            "company": "StartupXYZ",
            "location": "Remote",
            "url": "https://indeed.com/viewjob?jk=def456",
            "description": "Kafka, Redis, PostgreSQL experience required.",
            "posted_at": datetime.utcnow().isoformat(),
        },
    ]
