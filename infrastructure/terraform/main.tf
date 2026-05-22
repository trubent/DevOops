terraform {
  required_providers {
    aws = {
      source = "hashicorp/aws"
      version = "~> 5.0"
    }
    random = {
      source = "hashicorp/random"
    }
  }
}

provider "aws" {
  region = "eu-central-1"
}

resource "random_id" "suffix" {
  byte_length = 4
}

resource "aws_key_pair" "devooops" {

  key_name = "devooops-key"

  public_key = file("~/.ssh/id_rsa.pub")
}

resource "aws_security_group" "devooops_sg" {

  name_prefix = "devooops-sg-"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  ingress {
    from_port   = 6443
    to_port     = 6443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_instance" "master" {
  ami           = "ami-0a628e1e89aaedf80"
  instance_type = "t3.small"

  key_name = aws_key_pair.devooops.key_name

  vpc_security_group_ids = [
    aws_security_group.devooops_sg.id
  ]

  tags = {
    Name = "devooops-master-${random_id.suffix.hex}"
  }
}

resource "aws_instance" "worker" {
  ami           = "ami-0a628e1e89aaedf80"
  instance_type = "t3.small"

  key_name = aws_key_pair.devooops.key_name

  vpc_security_group_ids = [
    aws_security_group.devooops_sg.id
  ]

  tags = {
    Name = "devooops-worker-${random_id.suffix.hex}"
  }
}
