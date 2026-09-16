"""Everything to do with terraform/, the primary composed infrastructure deployment."""

from pydantic import BaseModel

INFRASTRUCTURE_TAGS = {"Project": "fogies-infrastructure"}


class InfrastructureVars(BaseModel):
    tags: dict[str, str] = {}


# Variables applied to terraform/.
INFRASTRUCTURE_VARS = InfrastructureVars(tags=INFRASTRUCTURE_TAGS)
