"""Pydantic model for pyfogies-tests-infrastructure.toml configuration."""

from pathlib import Path

from fogies.config import load_config
from pydantic import BaseModel

from tasks.paths import TEMPLATE_PYFOGIES_TESTS_INFRASTRUCTURE_PATH


class _AwsConfig(BaseModel):
    profile: str


class PyfogiesTestsInfrastructureConfig(BaseModel):
    aws: _AwsConfig

    @staticmethod
    def load(*, path: Path) -> "PyfogiesTestsInfrastructureConfig":
        """Load and validate configuration from a TOML file.

        Created from a template if it doesn't exist yet.
        """
        return load_config(
            path=path,
            model=PyfogiesTestsInfrastructureConfig,
            template_factory=lambda: TEMPLATE_PYFOGIES_TESTS_INFRASTRUCTURE_PATH.read_text(
                encoding="utf-8"
            ),
        )
