terraform {
  required_version = ">= 1.0"
  required_providers {
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.23"
    }
  }
}

# For local/minikube - use default kubeconfig
# For cloud: configure provider with cluster credentials
provider "kubernetes" {
  config_path = var.kube_config_path
}

variable "kube_config_path" {
  description = "Path to kubeconfig file"
  type        = string
  default     = "~/.kube/config"
}

variable "namespace" {
  description = "Kubernetes namespace for SmartApply"
  type        = string
  default     = "smartapply"
}

resource "kubernetes_namespace" "smartapply" {
  metadata {
    name = var.namespace
    labels = {
      "app.kubernetes.io/name" = "smartapply"
    }
  }
}
