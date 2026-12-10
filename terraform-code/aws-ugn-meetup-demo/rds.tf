# Postgres in the private subnets: only the web server can reach it.
resource "aws_db_subnet_group" "db" {
  provider   = aws.aws-ugn-meetup
  name       = "aws-ugn-meetup-db"
  subnet_ids = module.vpc.private_subnets
}

resource "aws_security_group" "db" {
  provider = aws.aws-ugn-meetup
  name     = "aws-ugn-meetup-db"
  vpc_id   = module.vpc.vpc_id

  ingress {
    from_port       = 5432
    to_port         = 5432
    protocol        = "tcp"
    security_groups = [aws_security_group.web.id]
  }
}

resource "aws_db_instance" "db" {
  provider               = aws.aws-ugn-meetup
  identifier             = "aws-ugn-meetup-db"
  engine                 = "postgres"
  engine_version         = "17"
  instance_class         = "db.t4g.micro"
  allocated_storage      = 20
  db_name                = "app"
  username               = "app"
  db_subnet_group_name   = aws_db_subnet_group.db.name
  vpc_security_group_ids = [aws_security_group.db.id]

  manage_master_user_password = true # password lives in Secrets Manager, not in code
  skip_final_snapshot         = true # demo only: no snapshot on destroy
}
