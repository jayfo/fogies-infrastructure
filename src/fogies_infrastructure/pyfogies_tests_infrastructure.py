"""Everything to do with terraform/pyfogies-tests/infrastructure/, infrastructure supporting pyfogies' own tests."""

from fogies.pyfogies import PyfogiesVersionFormat, pyfogies_version
from pydantic import BaseModel

PYFOGIES_TESTS_INFRASTRUCTURE_TAGS = {"Project": "pyfogies-tests"}


class PyfogiesTestsInfrastructureRootVars(BaseModel):
    pyfogies_version: str
    tags: dict[str, str] = {}


# Variables applied to terraform/pyfogies-tests/infrastructure/.
PYFOGIES_TESTS_INFRASTRUCTURE_VARS = PyfogiesTestsInfrastructureRootVars(
    pyfogies_version=pyfogies_version(version_format=PyfogiesVersionFormat.GIT_TAG),
    tags=PYFOGIES_TESTS_INFRASTRUCTURE_TAGS,
)
