resource "aws_route53_record" "web" {
  provider = aws.aws-ugn-meetup
  zone_id  = "Z027447727OEOG72VHVF7" # aws-ugn-meetup.purutuladhar.com
  name     = "aws-ugn-meetup.purutuladhar.com"
  type     = "A"
  ttl      = 60
  records  = [aws_eip.web.public_ip]
}
