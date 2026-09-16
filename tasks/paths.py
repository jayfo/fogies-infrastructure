"""Paths used in this development environment."""

from pathlib import Path

# Secrets directory.
PATH_SECRETS = Path("secrets")

# Path to the AWS profile secrets configuration file.
PATH_SECRETS_AWS = PATH_SECRETS / "aws.toml"

# Path to the infrastructure configuration file.
PATH_SECRETS_INFRASTRUCTURE = PATH_SECRETS / "infrastructure.toml"

# Path to the infrastructure configuration template.
PATH_TEMPLATE_INFRASTRUCTURE = Path("templates/infrastructure.toml.template")

# Staging directory.
PATH_STAGING = Path(".staging")

# Binary cache directory (inside staging).
PATH_STAGING_BINARY_CACHE = PATH_STAGING / "bin"

# Terraform root configuration directory.
PATH_TERRAFORM = Path("terraform")

# Terraform root configuration directory bootstrapping the state backend.
PATH_TERRAFORM_BACKEND = Path("terraform-backend")

# Status of the bootstrapped backend itself, and of states connected to it
# (currently just terraform/'s own state). Intended to be committed; see
# BackendStatus.
PATH_TERRAFORM_BACKEND_STATUS = Path("terraform-backend-status.toml")
