# SmartApply Terraform

Infrastructure as Code for the Job Application Automation Pipeline.

## Usage

```bash
terraform init
terraform plan
terraform apply
```

## Prerequisites

- Terraform >= 1.0
- Kubernetes cluster (minikube, kind, or cloud)
- kubeconfig configured

## Variables

| Variable | Description | Default |
|----------|-------------|---------|
| kube_config_path | Path to kubeconfig | ~/.kube/config |
| namespace | K8s namespace | smartapply |
| environment | dev/staging/prod | dev |
