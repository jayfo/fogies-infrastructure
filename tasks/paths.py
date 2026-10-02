"""Paths used in this development environment."""

from pathlib import Path

# Secrets directory.
SECRETS_PATH = Path("secrets")

# Path to the AWS profile secrets configuration file.
SECRETS_AWS_PATH = SECRETS_PATH / "aws.toml"

# Path to the infrastructure configuration file.
SECRETS_INFRASTRUCTURE_PATH = SECRETS_PATH / "infrastructure.toml"

# Path to the pyfogies-tests infrastructure configuration file.
SECRETS_PYFOGIES_TESTS_INFRASTRUCTURE_PATH = (
    SECRETS_PATH / "pyfogies-tests-infrastructure.toml"
)

# Path to the infrastructure configuration template.
TEMPLATE_INFRASTRUCTURE_PATH = Path("templates/infrastructure.toml.template")

# Path to the pyfogies-tests infrastructure configuration template.
TEMPLATE_PYFOGIES_TESTS_INFRASTRUCTURE_PATH = Path(
    "templates/pyfogies-tests-infrastructure.toml.template"
)

# Staging directory.
STAGING_PATH = Path(".staging")

# Binary cache directory (inside staging).
STAGING_BINARY_CACHE_PATH = STAGING_PATH / "bin"

# Terraform root configuration directory.
TERRAFORM_PATH = Path("terraform")

# Terraform root configuration directory bootstrapping the state backend.
TERRAFORM_BACKEND_PATH = Path("terraform-backend")

# Status of the bootstrapped backend itself, and of states connected to it
# (currently just terraform/'s own state). Intended to be committed; see
# BackendStatus.
TERRAFORM_BACKEND_STATUS_PATH = Path("terraform-backend-status.toml")
