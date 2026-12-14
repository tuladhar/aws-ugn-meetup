# From Cloud to Code: Terraform on AWS

Code from the talk **"Terraform on AWS: Your First Infrastructure as Code Project"** at the AWS User Group Nepal meetup, 10 December 2026.

`aws-ugn-meetup-demo/` is the live demo from the talk. It builds, from code:

- A VPC with 2 public and 2 private subnets and a NAT gateway, using the [terraform-aws-modules/vpc](https://registry.terraform.io/modules/terraform-aws-modules/vpc/aws/latest) module
- A security group that allows HTTP
- An EC2 instance (`t3.micro`) with an Elastic IP that serves a web page with nginx
- A Postgres database on RDS (`db.t4g.micro`) in the private subnets, reachable only from the web server. Its password is kept in Secrets Manager, not in code
- A Route 53 DNS record that points to the web server

## Run it yourself

**You need:** an AWS account, the [AWS CLI](https://aws.amazon.com/cli/) and [Terraform](https://developer.hashicorp.com/terraform/install).

Before you start:

- `provider.tf` uses an AWS CLI profile named `aws-ugn-meetup`. Create it with `aws configure --profile aws-ugn-meetup` and set the region to `us-east-1`, or change the profile name.
- `dns.tf` points a name in the speaker's own Route 53 hosted zone. Delete `dns.tf`, or change it to a hosted zone you own.

```sh
git clone https://github.com/tuladhar/aws-ugn-meetup.git
cd aws-ugn-meetup/terraform-code/aws-ugn-meetup-demo

terraform init
terraform plan
terraform apply     # type "yes"
```

## Clean up: don't skip this

The NAT gateway, the EC2 instance and the database cost money while they run. When you're done:

```sh
terraform destroy   # type "yes"
```

## Files

| File | What it holds |
| --- | --- |
| `provider.tf` | The AWS provider and the CLI profile it uses |
| `vpc.tf` | The VPC module: subnets, NAT gateway, route tables |
| `sg.tf` | The web server's security group |
| `ec2.tf` | The EC2 instance and its Elastic IP |
| `user_data.sh` | The boot script that installs nginx and adds the page |
| `rds.tf` | The Postgres database, its subnet group and security group |
| `dns.tf` | The Route 53 record for the web server |
