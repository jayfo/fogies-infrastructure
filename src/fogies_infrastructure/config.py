"""Pydantic model for infrastructure.toml configuration."""

from pathlib import Path

from fogies.config import load_config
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
        return load_config(
            path=path,
            model=FogiesInfrastructureConfig,
            template_factory=lambda: TEMPLATE_INFRASTRUCTURE_PATH.read_text(
                encoding="utf-8"
            ),
        )
