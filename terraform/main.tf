terraform {
  required_version = "~> 1.14.0"

  # Configured at init time via -backend-config; see terraform-backend/.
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
}

# Route 53 domain registration is only accessible via us-east-1.
provider "aws" {
  alias  = "us_east_1"
  region = "us-east-1"
}

variable "tags" {
  description = "Tags to apply to created resources."
  type        = map(string)
  default     = {}
}
