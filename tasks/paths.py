"""Paths used in this development environment."""

from pathlib import Path

# Secrets directory.
SECRETS_PATH = Path("secrets")

# Path to the AWS profile secrets configuration file.
SECRETS_AWS_PATH = SECRETS_PATH / "aws.toml"

# Path to the claude-sync configuration file.
SECRETS_CLAUDE_SYNC_PATH = SECRETS_PATH / "claude-sync.toml"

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

# Directory containing the Terraform root configuration directories.
TERRAFORM_PATH = Path("terraform")

# Terraform root configuration directory.
TERRAFORM_INFRASTRUCTURE_PATH = TERRAFORM_PATH / "infrastructure"

# Terraform root configuration directory bootstrapping the state backend.
TERRAFORM_BACKEND_PATH = TERRAFORM_PATH / "backend"

# Status of the bootstrapped backend itself, and of states connected to it
# (currently just terraform/infrastructure/'s own state). Intended to be committed; see
# BackendStatus.
TERRAFORM_BACKEND_STATUS_PATH = Path("terraform-backend-status.toml")

# Terraform root configuration directory for the pyfogies-tests infrastructure.
TERRAFORM_PYFOGIES_TESTS_INFRASTRUCTURE_PATH = (
    TERRAFORM_PATH / "pyfogies-tests" / "infrastructure"
)

# Terraform root configuration directory bootstrapping the pyfogies-tests
# state backend.
TERRAFORM_PYFOGIES_TESTS_BACKEND_PATH = TERRAFORM_PATH / "pyfogies-tests" / "backend"

# Status of the bootstrapped pyfogies-tests backend itself, and of states
# connected to it (currently just terraform/pyfogies-tests/infrastructure/'s own state).
# Intended to be committed; see BackendStatus.
TERRAFORM_PYFOGIES_TESTS_BACKEND_STATUS_PATH = Path(
    "pyfogies-tests-backend-status.toml"
)
