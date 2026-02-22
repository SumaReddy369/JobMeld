variable "environment" {
  description = "Environment (dev, staging, prod)"
  type        = string
  default     = "dev"
}

variable "worker_replicas" {
  description = "Initial worker replicas"
  type        = number
  default     = 2
}

variable "worker_max_replicas" {
  description = "Max worker replicas for HPA"
  type        = number
  default     = 10
}
