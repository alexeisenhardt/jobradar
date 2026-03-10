variable "project_id" {
  description = "Google Cloud project ID"
  type        = string
  default     = "***REMOVED-PROJECT-ID***"
}

variable "region" {
  description = "Google Cloud region"
  type        = string
  default     = "europe-west1"
}

variable "gemini_api_key" {
  description = "API key for Gemini"
  type        = string
  sensitive   = true
}
