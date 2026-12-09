# From Cloud to Code: Terraform on AWS

Code from the talk **"Terraform on AWS: Your First Infrastructure as Code Project"** at the AWS User Group Nepal meetup, 10 December 2026.

`aws-ugn-meetup-demo/` is the live demo from the talk: a `provider.tf` that uses the `aws-ugn-meetup` AWS CLI profile, ready for `terraform init`.

It builds a small web app, `myawesomeapp`, from code:

- A VPC with 2 public and 2 private subnets, an internet gateway, a NAT gateway and route tables, using the [terraform-aws-modules/vpc](https://registry.terraform.io/modules/terraform-aws-modules/vpc/aws/latest) module
- A security group that allows HTTP
- An EC2 instance (Amazon Linux 2023, `t3.micro`) that serves a web page

## Run it yourself

**You need:** an AWS account, the [AWS CLI](https://aws.amazon.com/cli/) and [Terraform](https://developer.hashicorp.com/terraform/install) 1.7 or newer.

```sh
# 1. Log in to AWS (never put keys in .tf files)
aws configure

# 2. Get the code
git clone https://github.com/tuladhar/aws-ugn-meetup.git
cd aws-ugn-meetup/terraform-code/myawesomeapp

# 3. Init, plan, apply
terraform init
terraform plan      # Plan: 21 to add
terraform apply     # type "yes"

# 4. Open the page (give the server about a minute to boot)
terraform output url
```

Try changing something, like the message, and run `terraform plan` again to see what Terraform would change:

```sh
terraform apply -var 'message=Namaste from Terraform!'
```

## Clean up: don't skip this

The NAT gateway and the EC2 instance cost money while they run. When you're done:

```sh
terraform destroy   # type "yes"
```

## Files

| File | What it holds |
| --- | --- |
| `provider.tf` | Terraform and AWS provider versions, and the region |
| `variables.tf` | Inputs: region, instance size, page message |
| `main.tf` | The VPC module, security group and EC2 instance |
| `outputs.tf` | Values printed after apply, like the URL |
| `user_data.sh.tftpl` | The boot script that starts the web server |
