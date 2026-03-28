# JobMeld - Distributed Job Application Automation Pipeline

A **distributed, fault-tolerant pipeline** that scrapes, deduplicates, and processes job listings from multiple sources. Built in Python and deployed on **Kubernetes**, leveraging **Kafka, Redis, and PostgreSQL** for scalability, high availability, and observability.

## Highlights / Metrics
- 60% reduction in manual application time
- HPA scales 2–10 worker replicas automatically
- 100+ job listings stored and tracked

## Role & Contributions
- Architected **end-to-end distributed pipeline** handling ingestion, deduplication, and automated application submissions.  
- Implemented **Kafka-based message queues** and **Zookeeper** for reliable, high-throughput data streaming.  
- Ensured **exactly-once processing** using Redis deduplication and idempotent writes to PostgreSQL.  
- Configured **Horizontal Pod Autoscaling (HPA)** for workers, scaling from 2–10 replicas under load.  
- Added **Prometheus metrics & Grafana dashboards** for queue depth, throughput, and success rates.  
- Automated **infrastructure deployment** with Kubernetes manifests, Helm, and Terraform.


## Results & Metrics
- **~60% reduction** in manual application effort  
- **100+ job listings** stored with full tracking and auditing  
- **Reliable deduplication** prevents duplicate applications  
- **HPA auto-scales workers** under load  
- **Observability dashboards** monitor system health in real-time  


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

## Quick Start

### Prerequisites
- Docker & Docker Compose  
- Python 3.11+  
- (Optional) kubectl & Terraform for K8s deployment  

### Local Development (Docker - Recommended)

docker compose up -d
docker compose logs -f scrapers workers

# Grafana: http://localhost:3000 (admin/admin)
# Prometheus: http://localhost:9090

### Local Development (Python)

# Start infrastructure only
docker compose up -d zookeeper kafka redis postgres prometheus grafana

# Run scrapers
cd scrapers && pip install -r requirements.txt && python main.py

# Run workers
cd workers && pip install -r requirements.txt && python main.py

### Kubernetes Deployment

# Build images
docker build -t jobmeld-scrapers:latest -f scrapers/Dockerfile .
docker build -t jobmeld-workers:latest -f workers/Dockerfile .

# Load into minikube/kind
minikube image load jobmeld-scrapers:latest
minikube image load jobmeld-workers:latest

# Deploy infrastructure
kubectl apply -k k8s/

## Project Structure

JobMeld/
├── scrapers/          # Job board scrapers (Python)
├── workers/           # Processing workers (Python)
├── api/               # Tracking API (optional)
├── shared/            # Shared libs (Kafka, Redis, DB)
├── k8s/               # Kubernetes manifests + HPA
├── terraform/         # Infrastructure as Code
├── monitoring/        # Prometheus & Grafana configs
├── scripts/           # DB init / utilities
└── docker-compose.yml

## System Design & Tradeoffs
- Kafka for message queueing → ensures scalability
- Redis deduplication prevents duplicate applications
- PostgreSQL for persistent job/app storage
- Python for flexibility; could swap Go for performance
- Kubernetes HPA ensures workers scale with load
