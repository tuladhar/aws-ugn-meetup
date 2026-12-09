resource "aws_instance" "web" {
  provider                    = aws.aws-ugn-meetup
  ami                         = "ami-0f3cf53976cd62294"
  instance_type               = "t3.micro"
  subnet_id                   = module.vpc.public_subnets[0]
  vpc_security_group_ids      = [aws_security_group.web.id]
  associate_public_ip_address = true

  user_data                   = <<-EOT
    #!/bin/bash
    apt-get update && apt-get install -y nginx
  EOT
  user_data_replace_on_change = true

  tags = {
    Name = "aws-ugn-meetup-web"
  }
}

resource "aws_eip" "web" {
  provider = aws.aws-ugn-meetup
  instance = aws_instance.web.id
}
