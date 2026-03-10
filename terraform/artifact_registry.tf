resource "google_artifact_registry_repository" "jobradar" {
  repository_id = "jobradar"
  location      = var.region
  format        = "DOCKER"
  description   = "Docker images for JobRadar"
}
