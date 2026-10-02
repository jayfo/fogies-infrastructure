"""Configuration of the Terraform backend bootstrapped by terraform/backend/."""

from fogies.pyfogies import PyfogiesVersionFormat, pyfogies_version
from fogies.terraform.backend import BackendConfig, BackendOutput, BackendVars
from pydantic import BaseModel

TERRAFORM_BACKEND_NAME = "fogies-infrastructure-backend"
TERRAFORM_BACKEND_REGION = "us-west-2"
TERRAFORM_BACKEND_TAGS = {"Project": "fogies-infrastructure-backend"}


class TerraformBackendVars(BackendVars):
    pyfogies_version: str


# Connection pointer for terraform/infrastructure/'s own state.
# A tenant only needs to declare its own state; it does not need to know
# about any other state sharing the same backend bucket.
INFRASTRUCTURE_BACKEND_CONFIG: BackendConfig = BackendConfig.for_state(
    name=TERRAFORM_BACKEND_NAME,
    region=TERRAFORM_BACKEND_REGION,
    state="infrastructure",
)

# Every state sharing the backend bucket. Add a new tenant's BackendConfig
# here so its state name reaches TERRAFORM_BACKEND_VARS without repeating the
# name elsewhere.
BACKEND_CONFIGS = [INFRASTRUCTURE_BACKEND_CONFIG]

# Variables applied to terraform/backend/.
TERRAFORM_BACKEND_VARS = TerraformBackendVars(
    name=TERRAFORM_BACKEND_NAME,
    pyfogies_version=pyfogies_version(version_format=PyfogiesVersionFormat.GIT_TAG),
    region=TERRAFORM_BACKEND_REGION,
    states=[config.state for config in BACKEND_CONFIGS],
    tags=TERRAFORM_BACKEND_TAGS,
)


class BackendRootOutput(BaseModel):
    """Root module output of applying terraform/backend/ itself."""

    backend: BackendOutput
