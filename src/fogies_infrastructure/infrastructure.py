"""Everything to do with terraform/infrastructure/, the primary composed infrastructure deployment."""

from fogies.pyfogies import PyfogiesVersionFormat, pyfogies_version
from pydantic import BaseModel

INFRASTRUCTURE_TAGS = {"Project": "fogies-infrastructure"}


class InfrastructureRootVars(BaseModel):
    pyfogies_version: str
    tags: dict[str, str] = {}


# Variables applied to terraform/infrastructure/.
INFRASTRUCTURE_VARS = InfrastructureRootVars(
    pyfogies_version=pyfogies_version(version_format=PyfogiesVersionFormat.GIT_TAG),
    tags=INFRASTRUCTURE_TAGS,
)
