"""Everything to do with terraform/, the primary composed infrastructure deployment."""

from pydantic import BaseModel


class InfrastructureVars(BaseModel):
    """terraform/ currently declares no variables; its content is hardcoded in the .tf."""


# Variables applied to terraform/.
INFRASTRUCTURE_VARS = InfrastructureVars()
