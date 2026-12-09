terraform {
  required_version = ">= 1.7"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.region # Credentials come from the AWS CLI or environment variables

  default_tags {
    tags = {
      Project   = "myawesomeapp"
      ManagedBy = "terraform"
    }
  }
}
