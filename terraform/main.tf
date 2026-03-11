terraform {
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 6.0"
    }
  }

  # To store state remotely (recommended for production), uncomment:
  # backend "gcs" {
  #   bucket = "<project-id>-tfstate"
  #   prefix = "jobradar"
  # }
}

provider "google" {
  project               = var.project_id
  region                = var.region
  user_project_override = true
  billing_project       = var.project_id
}
