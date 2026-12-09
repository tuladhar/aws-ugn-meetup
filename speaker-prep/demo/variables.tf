variable "region" {
  description = "AWS region to deploy into"
  type        = string
  default     = "ap-south-1" # Mumbai, closest region to Nepal
}

variable "instance_type" {
  description = "EC2 instance size"
  type        = string
  default     = "t3.micro"
}

variable "message" {
  description = "Text shown on the web page"
  type        = string
  default     = "Hello, AWS User Group Nepal!"
}
