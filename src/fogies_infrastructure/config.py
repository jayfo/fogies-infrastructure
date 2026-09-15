"""Pydantic model for infrastructure.toml configuration."""

import tomllib
from pathlib import Path

from fogies.templates import ensure_from_template
from pydantic import BaseModel

_PATH_TEMPLATE_INFRASTRUCTURE = Path("templates/infrastructure.toml.template")


def _infrastructure_toml_template_factory() -> str:
    return _PATH_TEMPLATE_INFRASTRUCTURE.read_text(encoding="utf-8")


class _AwsConfig(BaseModel):
    profile: str


class FogiesInfrastructureConfig(BaseModel):
    aws: _AwsConfig

    @staticmethod
    def load(*, path: Path) -> "FogiesInfrastructureConfig":
        """Load and validate configuration from a TOML file.

        Created from a template if it doesn't exist yet.
        """
        ensure_from_template(
            path=path, template_factory=_infrastructure_toml_template_factory
        )
        with path.open("rb") as f:
            data = tomllib.load(f)
        return FogiesInfrastructureConfig.model_validate(data)
