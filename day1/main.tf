terraform {
    backend "s3" {
    bucket = "novatech-basic"
    key    = "dev/terraform.tfstate"
    region = "ap-southeast-2"
    use_lockfile = true
    encrypt = true
  }
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.92"
    }
  }


  

  required_version = ">= 1.2"
}


# AWS Provider
provider "aws" {
  region = "ap-southeast-2"
}

# EC2 Instance
resource "aws_instance" "example" {
  ami           = "ami-0c33c6bd24cee108b" # Ubuntu basic
  instance_type = "t3.micro"

  tags = {
    Name = "example-ec2"
    Environment = "dev"
  }
}

