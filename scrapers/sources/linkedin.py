"""LinkedIn job scraper - mock implementation for demo."""
import uuid
from datetime import datetime, timedelta


def scrape_linkedin_mock():
    """Mock LinkedIn scraper - returns sample job listings."""
    return [
        {
            "external_id": f"linkedin-{uuid.uuid4().hex[:12]}",
            "title": "DevOps Engineer",
            "company": "CloudCo",
            "location": "New York, NY",
            "url": "https://linkedin.com/jobs/view/123",
            "description": "Kubernetes, Terraform, Prometheus.",
            "posted_at": (datetime.utcnow() - timedelta(hours=6)).isoformat(),
        },
    ]
