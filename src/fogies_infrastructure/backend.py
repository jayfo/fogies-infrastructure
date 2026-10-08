"""Configuration of the Terraform backend bootstrapped by terraform/backend/."""

from fogies.pyfogies import PyfogiesVersionFormat, pyfogies_version
from fogies.terraform.backend import BackendConfig, BackendOutput, BackendVars
from pydantic import BaseModel

BACKEND_NAME = "fogies-infrastructure-backend"
BACKEND_REGION = "us-west-2"
BACKEND_TAGS = {"Project": "fogies-infrastructure-backend"}


class BackendRootVars(BackendVars):
    pyfogies_version: str


# Connection pointer for terraform/infrastructure/'s own state.
# A tenant only needs to declare its own state; it does not need to know
# about any other state sharing the same backend bucket.
INFRASTRUCTURE_BACKEND_CONFIG: BackendConfig = BackendConfig.for_state(
    backend_name=BACKEND_NAME,
    region=BACKEND_REGION,
    state_name="infrastructure",
)

# Every state sharing the backend bucket. Add a new tenant's BackendConfig
# here so its state name reaches BACKEND_VARS without repeating the
# name elsewhere.
BACKEND_CONFIGS = [INFRASTRUCTURE_BACKEND_CONFIG]

# Variables applied to terraform/backend/.
BACKEND_VARS = BackendRootVars(
    backend_name=BACKEND_NAME,
    pyfogies_version=pyfogies_version(version_format=PyfogiesVersionFormat.GIT_TAG),
    region=BACKEND_REGION,
    state_names=[backend_config.state_name for backend_config in BACKEND_CONFIGS],
    tags=BACKEND_TAGS,
)


class BackendRootOutput(BaseModel):
    """Root module output of applying terraform/backend/ itself."""

    backend: BackendOutput
