"""Invoke tasks for this project."""

import contextlib
from collections.abc import Generator

import colorama
import fogies.tasks.access_key
import fogies.tasks.format
import fogies.tasks.lint
import fogies.tasks.terraform
import fogies.tasks.terraform_backend
from fogies.terraform.backend import BackendVars
from fogies.tools.aws_environ import AwsEnviron, aws_environ_from_config
from fogies.tools.terraform import terraform_tfbackend, terraform_tfvars
from invoke.collection import Collection

from fogies_infrastructure.backend import (
    BACKEND_CONFIGS,
    INFRASTRUCTURE_BACKEND_CONFIG,
    TERRAFORM_BACKEND_NAME,
    TERRAFORM_BACKEND_REGION,
    TERRAFORM_BACKEND_TAGS,
    BackendRootOutput,
)
from fogies_infrastructure.config import FogiesInfrastructureConfig
from fogies_infrastructure.infrastructure import INFRASTRUCTURE_VARS
from tasks.paths import (
    SECRETS_AWS_PATH,
    SECRETS_INFRASTRUCTURE_PATH,
    STAGING_BINARY_CACHE_PATH,
    STAGING_PATH,
    TERRAFORM_BACKEND_PATH,
    TERRAFORM_BACKEND_STATUS_PATH,
    TERRAFORM_PATH,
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
        config_path=SECRETS_AWS_PATH,
        profile_name=infrastructure_config.aws.profile,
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
    fogies.tasks.access_key.get_collection(aws_environ_factory=_aws_environ_factory)
)

# A collection for applying and destroying the state backend.
# Applied first, and rarely touched again; see terraform-backend/main.tf.
_collection_backend = Collection("backend")
_collection_backend.add_task(
    fogies.tasks.terraform_backend.get_task_backend_apply(
        binary_cache_path=STAGING_BINARY_CACHE_PATH,
        module_path=TERRAFORM_BACKEND_PATH,
        aws_environ_factory=_aws_environ_factory,
        backend_status_path=TERRAFORM_BACKEND_STATUS_PATH,
        tfvars_factory=lambda: terraform_tfvars(
            path=PATH_STAGING / "backend.tfvars.json",
            variables=BackendVars(
                name=TERRAFORM_BACKEND_NAME,
                region=TERRAFORM_BACKEND_REGION,
                states=[config.state for config in BACKEND_CONFIGS],
                tags=TERRAFORM_BACKEND_TAGS,
            ),
        ),
        output_model=BackendRootOutput,
        output_model_get_backend=lambda output: output.backend,
    )
)
_collection_backend.add_task(
    fogies.tasks.terraform_backend.get_task_backend_destroy(
        binary_cache_path=STAGING_BINARY_CACHE_PATH,
        module_path=TERRAFORM_BACKEND_PATH,
        aws_environ_factory=_aws_environ_factory,
        backend_status_path=TERRAFORM_BACKEND_STATUS_PATH,
        tfvars_factory=lambda: terraform_tfvars(
            path=PATH_STAGING / "backend.tfvars.json",
            variables=BackendVars(
                name=TERRAFORM_BACKEND_NAME,
                region=TERRAFORM_BACKEND_REGION,
                states=[config.state for config in BACKEND_CONFIGS],
                tags=TERRAFORM_BACKEND_TAGS,
            ),
        ),
        output_model=BackendRootOutput,
        output_model_get_backend=lambda output: output.backend,
    )
)
namespace.add_collection(_collection_backend)

# A collection for applying and destroying infrastructure.
_collection_infrastructure = Collection("infrastructure")
_collection_infrastructure.add_task(
    fogies.tasks.terraform.get_task_apply(
        binary_cache_path=STAGING_BINARY_CACHE_PATH,
        module_path=TERRAFORM_PATH,
        aws_environ_factory=_aws_environ_factory,
        backend=INFRASTRUCTURE_BACKEND_CONFIG,
        backend_status_path=TERRAFORM_BACKEND_STATUS_PATH,
        tfbackend_factory=lambda: terraform_tfbackend(
            path=STAGING_PATH / "infrastructure.tfbackend",
            backend=INFRASTRUCTURE_BACKEND_CONFIG,
        ),
        tfvars_factory=lambda: terraform_tfvars(
            path=STAGING_PATH / "infrastructure.tfvars.json",
            variables=INFRASTRUCTURE_VARS,
        ),
    )
)
_collection_infrastructure.add_task(
    fogies.tasks.terraform.get_task_destroy(
        binary_cache_path=STAGING_BINARY_CACHE_PATH,
        module_path=TERRAFORM_PATH,
        aws_environ_factory=_aws_environ_factory,
        backend=INFRASTRUCTURE_BACKEND_CONFIG,
        backend_status_path=TERRAFORM_BACKEND_STATUS_PATH,
        tfbackend_factory=lambda: terraform_tfbackend(
            path=STAGING_PATH / "infrastructure.tfbackend",
            backend=INFRASTRUCTURE_BACKEND_CONFIG,
        ),
        tfvars_factory=lambda: terraform_tfvars(
            path=STAGING_PATH / "infrastructure.tfvars.json",
            variables=INFRASTRUCTURE_VARS,
        ),
    )
)
namespace.add_collection(_collection_infrastructure)
