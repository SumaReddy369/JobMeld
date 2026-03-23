# JobMeld - Job Application Automation Pipeline

A distributed pipeline using Kafka, Redis, and PostgreSQL to scrape, deduplicate, and process job listings from multiple sources. Deployed on Kubernetes with auto-scaling, Prometheus metrics, and Grafana dashboards for observability.

## Results & Metrics
- ~60% reduction in manual application time
- Redis deduplication prevents duplicate applications
- 100+ job listings stored with full tracking
- HPA auto-scales workers from 2–10 replicas under load
- Grafana dashboards track queue depth & application success rate

## Tech Stack

| Category | Technologies |
|----------|--------------|
| **Languages** | Python 3.11 |
| **Message Queue** | Apache Kafka, Zookeeper |
| **Cache / Dedup** | Redis |
| **Database** | PostgreSQL |
| **Key Libraries** | kafka-python, redis, psycopg2, requests, beautifulsoup4, prometheus-client, Flask |
| **Containers** | Docker, Docker Compose |
| **Orchestration** | Kubernetes, Kustomize |
| **Infrastructure as Code** | Terraform |
| **Monitoring** | Prometheus, Grafana, Kafka Exporter |

## Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Scrapers  │────▶│    Kafka    │────▶│   Workers   │
│ (Indeed,    │     │   Topics    │     │ (dedup,     │
│  LinkedIn)  │     │             │     │  process)   │
└─────────────┘     └─────────────┘     └──────┬──────┘
                                              │
                    ┌─────────────┐            │
                    │    Redis    │◀───────────┤
                    │ (dedup)    │            │
                    └─────────────┘            ▼
                                    ┌─────────────────┐
                                    │   PostgreSQL    │
                                    │ (jobs, apps)    │
                                    └─────────────────┘
```

## Quick Start

### Prerequisites

- Docker & Docker Compose
- Python 3.11+
- (Optional) kubectl, Terraform for K8s deployment

### Local Development (Docker - Recommended)

```bash
# Start full stack (Kafka, Redis, PostgreSQL, Prometheus, Grafana, scrapers, workers)
docker compose up -d

# View logs
docker compose logs -f scrapers workers

# Grafana: http://localhost:3000 (admin/admin)
# Prometheus: http://localhost:9090
```

### Local Development (Python)

```bash
# Start infrastructure only
docker compose up -d zookeeper kafka redis postgres prometheus grafana

# Run scrapers (produces to Kafka)
cd scrapers && pip install -r requirements.txt && python main.py

# Run workers (consumes from Kafka, deduplicates, stores)
cd workers && pip install -r requirements.txt && python main.py
```

### Kubernetes Deployment

```bash
# Build images (from project root)
docker build -t smartapply-scrapers:latest -f scrapers/Dockerfile .
docker build -t smartapply-workers:latest -f workers/Dockerfile .

# Load into cluster (minikube/kind)
minikube image load smartapply-scrapers:latest
minikube image load smartapply-workers:latest

# Deploy infrastructure (Kafka, Redis, Postgres - use Helm or deploy separately)
# Then deploy SmartApply services:
kubectl apply -k k8s/

# Or use Terraform for namespace
cd terraform && terraform init && terraform apply
kubectl apply -f k8s/
```

## Project Structure

```
SmartApply/
├── scrapers/          # Job board scrapers (Python)
├── workers/           # Processing workers (Python)
├── api/               # Tracking API (optional)
├── shared/            # Shared libs (Kafka, Redis, DB)
├── k8s/               # Kubernetes manifests + HPA
├── terraform/         # Infrastructure as Code
├── monitoring/        # Prometheus & Grafana configs
├── scripts/           # DB init
└── docker-compose.yml
```
