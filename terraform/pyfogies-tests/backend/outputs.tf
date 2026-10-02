output "backend" {
  description = "Entire backend module output; used to configure the S3 backend for terraform/pyfogies-tests/infrastructure/."
  value       = module.backend
}
