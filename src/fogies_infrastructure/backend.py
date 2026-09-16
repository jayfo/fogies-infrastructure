"""Configuration of the Terraform backend bootstrapped by terraform-backend/."""

from fogies.terraform.backend import BackendConfig, BackendOutput
from pydantic import BaseModel

TERRAFORM_BACKEND_NAME = "fogies-infrastructure-backend"
TERRAFORM_BACKEND_REGION = "us-west-2"
TERRAFORM_BACKEND_TAGS = {"Project": "fogies-infrastructure-backend"}

# Connection pointer for terraform/'s own state.
# A tenant only needs to declare its own state; it does not need to know
# about any other state sharing the same backend bucket.
INFRASTRUCTURE_BACKEND_CONFIG: BackendConfig = BackendConfig.for_state(
    name=TERRAFORM_BACKEND_NAME,
    region=TERRAFORM_BACKEND_REGION,
    state="infrastructure",
)

# Every state sharing the backend bucket. Add a new tenant's BackendConfig
# here so its state name reaches the BackendVars built for terraform-backend/
# (see tasks/__init__.py) without repeating the name elsewhere.
BACKEND_CONFIGS = [INFRASTRUCTURE_BACKEND_CONFIG]


class BackendRootOutput(BaseModel):
    """Root module output of applying terraform-backend/ itself."""

    backend: BackendOutput
