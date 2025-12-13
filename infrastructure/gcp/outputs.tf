output "artifact_registry_url" {
  description = "The URL of the Artifact Registry repository"
  value       = "${var.region}-docker.pkg.dev/${var.project_id}/${google_artifact_registry_repository.app_repo.name}"
}

output "frontend_bucket_url" {
  description = "The URL of the frontend GCS bucket"
  value       = google_storage_bucket.frontend_bucket.url
}
