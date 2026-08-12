"""Pydantic model for infrastructure.toml configuration."""

import tomllib
from pathlib import Path

from pydantic import BaseModel


class _AwsConfig(BaseModel):
    profile: str


class FogiesInfrastructureConfig(BaseModel):
    aws: _AwsConfig

    @staticmethod
    def load(*, path: Path) -> "FogiesInfrastructureConfig":
        """Load and validate configuration from a TOML file.

        Raises FileNotFoundError if the file does not exist.
        """
        if not path.exists():
            raise FileNotFoundError(
                "Infrastructure configuration file not found: '{}'.\nSee provided template.".format(
                    path
                )
            )
        with path.open("rb") as f:
            data = tomllib.load(f)
        return FogiesInfrastructureConfig.model_validate(data)
