"""Pydantic model for infrastructure.toml configuration."""

import tomllib
from pathlib import Path

from fogies.templates import ensure_from_template
from pydantic import BaseModel

from tasks.paths import TEMPLATE_INFRASTRUCTURE_PATH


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
            path=path,
            template_factory=lambda: TEMPLATE_INFRASTRUCTURE_PATH.read_text(
                encoding="utf-8"
            ),
        )
        with path.open("rb") as f:
            data = tomllib.load(f)
        return FogiesInfrastructureConfig.model_validate(data)
