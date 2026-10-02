"""Configuration of the Terraform backend bootstrapped by terraform/pyfogies-tests/backend/."""

from fogies.pyfogies import PyfogiesVersionFormat, pyfogies_version
from fogies.terraform.backend import BackendConfig, BackendOutput, BackendVars
from pydantic import BaseModel

PYFOGIES_TESTS_TERRAFORM_BACKEND_NAME = "pyfogies-tests-backend"
PYFOGIES_TESTS_TERRAFORM_BACKEND_REGION = "us-west-2"
PYFOGIES_TESTS_TERRAFORM_BACKEND_TAGS = {"Project": "pyfogies-tests-backend"}


class PyfogiesTestsTerraformBackendVars(BackendVars):
    pyfogies_version: str


# Connection pointer for terraform/pyfogies-tests/infrastructure/'s own state.
# A tenant only needs to declare its own state; it does not need to know
# about any other state sharing the same backend bucket.
PYFOGIES_TESTS_INFRASTRUCTURE_BACKEND_CONFIG: BackendConfig = BackendConfig.for_state(
    name=PYFOGIES_TESTS_TERRAFORM_BACKEND_NAME,
    region=PYFOGIES_TESTS_TERRAFORM_BACKEND_REGION,
    state="infrastructure",
)

# Every state sharing the backend bucket. Add a new tenant's BackendConfig
# here so its state name reaches PYFOGIES_TESTS_TERRAFORM_BACKEND_VARS without
# repeating the name elsewhere.
PYFOGIES_TESTS_BACKEND_CONFIGS = [PYFOGIES_TESTS_INFRASTRUCTURE_BACKEND_CONFIG]

# Variables applied to terraform/pyfogies-tests/backend/.
PYFOGIES_TESTS_TERRAFORM_BACKEND_VARS = PyfogiesTestsTerraformBackendVars(
    name=PYFOGIES_TESTS_TERRAFORM_BACKEND_NAME,
    pyfogies_version=pyfogies_version(version_format=PyfogiesVersionFormat.GIT_TAG),
    region=PYFOGIES_TESTS_TERRAFORM_BACKEND_REGION,
    states=[config.state for config in PYFOGIES_TESTS_BACKEND_CONFIGS],
    tags=PYFOGIES_TESTS_TERRAFORM_BACKEND_TAGS,
)


class PyfogiesTestsBackendRootOutput(BaseModel):
    """Root module output of applying terraform/pyfogies-tests/backend/ itself."""

    backend: BackendOutput
