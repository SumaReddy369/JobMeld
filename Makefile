.PHONY: up down build logs test

up:
	docker compose up -d

down:
	docker compose down

build:
	docker compose build

logs:
	docker compose logs -f scrapers workers

test:
	cd scrapers && pip install -r requirements.txt && python -c "from scrapers.sources.indeed import scrape_indeed_mock; print(scrape_indeed_mock())"
	cd workers && pip install -r requirements.txt && python -c "from shared.redis_client import get_redis; print('Redis OK')"
