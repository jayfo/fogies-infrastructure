"""Invoke tasks for this project."""

import contextlib
from collections.abc import Generator

import colorama
import fogies.tasks.access_key
import fogies.tasks.claude_code
import fogies.tasks.claude_desktop
import fogies.tasks.claude_sync
import fogies.tasks.format
import fogies.tasks.lint
import fogies.tasks.terraform
import fogies.tasks.terraform_backend
from fogies.tools.aws_environ import AwsEnviron, aws_environ_from_config
from fogies.tools.terraform import terraform_tfbackend, terraform_tfvars
from invoke.collection import Collection

from fogies_infrastructure.backend import (
    BACKEND_VARS,
    INFRASTRUCTURE_BACKEND_CONFIG,
    BackendRootOutput,
)
from fogies_infrastructure.config import FogiesInfrastructureConfig
from fogies_infrastructure.infrastructure import INFRASTRUCTURE_VARS
from fogies_infrastructure.pyfogies_tests_backend import (
    PYFOGIES_TESTS_BACKEND_VARS,
    PYFOGIES_TESTS_INFRASTRUCTURE_BACKEND_CONFIG,
    PyfogiesTestsBackendRootOutput,
)
from fogies_infrastructure.pyfogies_tests_config import (
    PyfogiesTestsInfrastructureConfig,
)
from fogies_infrastructure.pyfogies_tests_infrastructure import (
    PYFOGIES_TESTS_INFRASTRUCTURE_VARS,
)
from tasks.paths import (
    SECRETS_AWS_PATH,
    SECRETS_CLAUDE_SYNC_PATH,
    SECRETS_INFRASTRUCTURE_PATH,
    SECRETS_PYFOGIES_TESTS_INFRASTRUCTURE_PATH,
    STAGING_BINARY_CACHE_PATH,
    STAGING_PATH,
    TERRAFORM_BACKEND_PATH,
    TERRAFORM_BACKEND_STATUS_PATH,
    TERRAFORM_INFRASTRUCTURE_PATH,
    TERRAFORM_PYFOGIES_TESTS_BACKEND_PATH,
    TERRAFORM_PYFOGIES_TESTS_BACKEND_STATUS_PATH,
    TERRAFORM_PYFOGIES_TESTS_INFRASTRUCTURE_PATH,
)


@contextlib.contextmanager
def _aws_environ_factory() -> Generator[AwsEnviron]:
    """Context manager applying AWS variables for the configured profile.

    Reads secrets/infrastructure.toml and secrets/aws.toml lazily, only when
    entered by a running task, so commands that don't touch AWS (e.g.
    `invoke -l`) don't require those files to exist.
    """
    infrastructure_config = FogiesInfrastructureConfig.load(
        path=SECRETS_INFRASTRUCTURE_PATH
    )
    with aws_environ_from_config(
        aws_config_path=SECRETS_AWS_PATH,
        profile_name=infrastructure_config.aws.profile,
        raise_if_env_exists=False,
    ) as env:
        yield env


@contextlib.contextmanager
def _pyfogies_tests_aws_environ_factory() -> Generator[AwsEnviron]:
    """Context manager applying AWS variables for the pyfogies-tests profile.

    Reads secrets/pyfogies-tests-infrastructure.toml and secrets/aws.toml
    lazily; see _aws_environ_factory().
    """
    infrastructure_config = PyfogiesTestsInfrastructureConfig.load(
        path=SECRETS_PYFOGIES_TESTS_INFRASTRUCTURE_PATH
    )
    with aws_environ_from_config(
        aws_config_path=SECRETS_AWS_PATH,
        profile_name=infrastructure_config.aws.profile,
        raise_if_env_exists=False,
    ) as env:
        yield env


# Root namespace for tasks.
namespace: Collection = Collection()

# Enable color output.
colorama.init()

# Tasks in the root collection.
namespace.add_task(
    fogies.tasks.format.get_task_format(
        fmt_black=True,
        fmt_isort=True,
        fmt_terraform=True,
        terraform_binary_cache_path=STAGING_BINARY_CACHE_PATH,
    )
)
namespace.add_task(fogies.tasks.lint.get_task_lint())
namespace.add_collection(
    fogies.tasks.access_key.get_collection(
        collection_name="access-key", aws_environ_factory=_aws_environ_factory
    )
)

# A collection for signing in to Claude Code, and for its sessions.
namespace.add_collection(
    fogies.tasks.claude_code.get_collection(
        collection_name="claude-code",
        binary_cache_path=STAGING_BINARY_CACHE_PATH,
    )
)

# A collection for the sessions that the Claude desktop app lists, and for
# opening others in it (e.g., sessions synced by claude-sync).
namespace.add_collection(
    fogies.tasks.claude_desktop.get_collection(
        collection_name="claude-desktop",
        binary_cache_path=STAGING_BINARY_CACHE_PATH,
    )
)

# A collection for setting up and running claude-sync on this machine.
namespace.add_collection(
    fogies.tasks.claude_sync.get_collection(
        collection_name="claude-sync",
        binary_cache_path=STAGING_BINARY_CACHE_PATH,
        claude_sync_config_path=SECRETS_CLAUDE_SYNC_PATH,
        aws_config_path=SECRETS_AWS_PATH,
    )
)

# A collection for applying and destroying the state backend.
# Applied first, and rarely touched again; see terraform/backend/main.tf.
namespace.add_collection(
    fogies.tasks.terraform_backend.get_collection(
        collection_name="backend",
        binary_cache_path=STAGING_BINARY_CACHE_PATH,
        module_path=TERRAFORM_BACKEND_PATH,
        aws_environ_factory=_aws_environ_factory,
        backend_status_path=TERRAFORM_BACKEND_STATUS_PATH,
        tfvars_factory=lambda: terraform_tfvars(
            path=STAGING_PATH / "backend.tfvars.json",
            variables=BACKEND_VARS,
        ),
        output_model=BackendRootOutput,
        output_model_get_backend=lambda output: output.backend,
    )
)

# A collection for applying and destroying infrastructure.
namespace.add_collection(
    fogies.tasks.terraform.get_collection(
        collection_name="infrastructure",
        binary_cache_path=STAGING_BINARY_CACHE_PATH,
        module_path=TERRAFORM_INFRASTRUCTURE_PATH,
        aws_environ_factory=_aws_environ_factory,
        backend_config=INFRASTRUCTURE_BACKEND_CONFIG,
        backend_status_path=TERRAFORM_BACKEND_STATUS_PATH,
        tfbackend_factory=lambda aws_environ: terraform_tfbackend(
            path=STAGING_PATH / "infrastructure.tfbackend",
            backend_config=INFRASTRUCTURE_BACKEND_CONFIG,
            aws_environ=aws_environ,
        ),
        tfvars_factory=lambda: terraform_tfvars(
            path=STAGING_PATH / "infrastructure.tfvars.json",
            variables=INFRASTRUCTURE_VARS,
        ),
    )
)

# Tasks for the pyfogies-tests account nest under its own name,
# e.g. pyfogies-tests.backend.apply.
_collection_pyfogies_tests = Collection("pyfogies-tests")
_collection_pyfogies_tests.add_collection(
    fogies.tasks.access_key.get_collection(
        collection_name="access-key",
        aws_environ_factory=_pyfogies_tests_aws_environ_factory,
    )
)

# A collection for applying and destroying the state backend.
# Applied first, and rarely touched again; see terraform/pyfogies-tests/backend/main.tf.
_collection_pyfogies_tests.add_collection(
    fogies.tasks.terraform_backend.get_collection(
        collection_name="backend",
        binary_cache_path=STAGING_BINARY_CACHE_PATH,
        module_path=TERRAFORM_PYFOGIES_TESTS_BACKEND_PATH,
        aws_environ_factory=_pyfogies_tests_aws_environ_factory,
        backend_status_path=TERRAFORM_PYFOGIES_TESTS_BACKEND_STATUS_PATH,
        tfvars_factory=lambda: terraform_tfvars(
            path=STAGING_PATH / "pyfogies-tests-backend.tfvars.json",
            variables=PYFOGIES_TESTS_BACKEND_VARS,
        ),
        output_model=PyfogiesTestsBackendRootOutput,
        output_model_get_backend=lambda output: output.backend,
    )
)

# A collection for applying and destroying infrastructure.
_collection_pyfogies_tests.add_collection(
    fogies.tasks.terraform.get_collection(
        collection_name="infrastructure",
        binary_cache_path=STAGING_BINARY_CACHE_PATH,
        module_path=TERRAFORM_PYFOGIES_TESTS_INFRASTRUCTURE_PATH,
        aws_environ_factory=_pyfogies_tests_aws_environ_factory,
        backend_config=PYFOGIES_TESTS_INFRASTRUCTURE_BACKEND_CONFIG,
        backend_status_path=TERRAFORM_PYFOGIES_TESTS_BACKEND_STATUS_PATH,
        tfbackend_factory=lambda aws_environ: terraform_tfbackend(
            path=STAGING_PATH / "pyfogies-tests-infrastructure.tfbackend",
            backend_config=PYFOGIES_TESTS_INFRASTRUCTURE_BACKEND_CONFIG,
            aws_environ=aws_environ,
        ),
        tfvars_factory=lambda: terraform_tfvars(
            path=STAGING_PATH / "pyfogies-tests-infrastructure.tfvars.json",
            variables=PYFOGIES_TESTS_INFRASTRUCTURE_VARS,
        ),
    )
)
namespace.add_collection(_collection_pyfogies_tests)
