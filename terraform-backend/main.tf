# This configuration bootstraps the S3 bucket used as the backend for terraform/.
# It intentionally uses local state: the bucket that would store its state does not exist until this applies.
terraform {
  required_version = "~> 1.14.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

provider "aws" {
  region = var.region
}

variable "name" {
  description = "Base prefix for backend resources."
  type        = string
}

variable "region" {
  description = "AWS region in which to create backend resources."
  type        = string
}

variable "states" {
  description = "Logical names of Terraform states to manage within this backend."
  type        = list(string)
}

variable "tags" {
  description = "Tags to apply to backend resources."
  type        = map(string)
  default     = {}
}

# TODO: switch to a versioned source.
# source = "git::https://github.com/fogies/pyfogies.git//terraform/backend?ref=vX.Y.Z"
module "backend" {
  source = "../../pyfogies/terraform/backend"

  name   = var.name
  region = var.region
  states = var.states
  tags   = var.tags
}
