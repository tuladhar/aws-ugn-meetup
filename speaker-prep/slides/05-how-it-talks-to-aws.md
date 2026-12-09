# Slide 5: How Terraform talks to AWS

Diagram: `.tf files` → **Terraform CLI** → **AWS provider** (plugin) → **AWS APIs** → EC2, S3, VPC...

- The provider turns your resource blocks into AWS API calls
- It uses the same credentials as the AWS CLI (`aws configure`, profiles, SSO)
- Terraform never logs in to the console. Everything goes through the API
