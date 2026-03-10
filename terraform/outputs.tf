output "service_url" {
  description = "URL of the Cloud Run service"
  value       = google_cloud_run_v2_service.jobradar.uri
}

output "artifact_registry_repository" {
  description = "Full path to the Artifact Registry repository"
  value       = "${var.region}-docker.pkg.dev/${var.project_id}/${google_artifact_registry_repository.jobradar.repository_id}"
}
