# This configuration bootstraps the S3 bucket used as the backend for terraform/pyfogies-tests/infrastructure/.
# It intentionally uses local state: the bucket that would store its state does not exist until this applies.
terraform {
  # ~> 1.15 required: pyfogies_version below is a `const = true` variable
  # used in a module source, only supported natively as of Terraform 1.15.
  required_version = "~> 1.15"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

provider "aws" {
  region = var.region

  default_tags {
    tags = var.tags
  }
}

variable "backend_name" {
  description = "Base prefix for backend resources."
  type        = string
}

variable "region" {
  description = "AWS region in which to create backend resources."
  type        = string
}

variable "state_names" {
  description = "Names of Terraform states to manage within this backend."
  type        = list(string)
}

variable "tags" {
  description = "Tags to apply to all resources created by the provider."
  type        = map(string)
  default     = {}
}

# Pins the git ref for any module sourced from pyfogies; resolved at init
# time via -var-file, since a module source must be a literal or, as of
# Terraform 1.15+, a `const = true` variable.
variable "pyfogies_version" {
  description = "Git ref of the pyfogies release to source Terraform modules from."
  type        = string
  const       = true
}

module "backend" {
  source = "git::https://github.com/fogies/pyfogies.git//terraform/backend?ref=${var.pyfogies_version}"

  backend_name = var.backend_name
  state_names  = var.state_names
}
