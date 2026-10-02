terraform {
  # ~> 1.15 required: pyfogies_version below is a `const = true` variable
  # used in a module source, only supported natively as of Terraform 1.15.
  required_version = "~> 1.15"

  # Configured at init time via -backend-config; see terraform/backend/.
  backend "s3" {}

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

provider "aws" {
  region = "us-west-2"

  default_tags {
    tags = var.tags
  }
}

# Route 53 domain registration is only accessible via us-east-1.
provider "aws" {
  alias  = "us_east_1"
  region = "us-east-1"

  default_tags {
    tags = var.tags
  }
}

variable "tags" {
  description = "Tags to apply to all resources created by the providers."
  type        = map(string)
  default     = {}
}

# Pins the git ref for any module sourced from pyfogies; resolved at init
# time via -var-file, since a module source must be a literal or, as of
# Terraform 1.15+, a `const = true` variable -- see hosted_zone.tf.
variable "pyfogies_version" {
  description = "Git ref of the pyfogies release to source Terraform modules from."
  type        = string
  const       = true
}
