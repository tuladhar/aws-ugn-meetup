resource "aws_instance" "web" {
  provider      = aws.aws-ugn-meetup
  ami           = "ami-0f3cf53976cd62294"
  instance_type = "t3.micro"
  subnet_id     = module.vpc.public_subnets[0]

  tags = {
    Name = "aws-ugn-meetup-web"
  }
}

resource "aws_eip" "web" {
  provider = aws.aws-ugn-meetup
  instance = aws_instance.web.id
}
