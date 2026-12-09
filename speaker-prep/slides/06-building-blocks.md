# Slide 6: The building blocks

Show one short snippet for each, from `../demo/`:

| Block | What it is | Demo example |
|---|---|---|
| `provider` | Which cloud and region | `provider "aws" { region = var.region }` |
| `resource` | Something Terraform creates and owns | `aws_instance.web`, `aws_security_group.web` |
| `data` | Something that already exists, looked up | default VPC, latest Amazon Linux AMI |
| `variable` | An input you can change | `var.message`, `var.instance_type` |
| `output` | A value printed after apply | `url` |

Point out references: `aws_security_group.web.id` links two resources, so Terraform knows the order to create them.
