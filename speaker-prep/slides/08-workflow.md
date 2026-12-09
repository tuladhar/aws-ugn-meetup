# Slide 8: The workflow

| Command | What it does |
|---|---|
| `terraform init` | Downloads providers, sets up the backend. Run once per project |
| `terraform plan` | Shows what will change. Changes nothing |
| `terraform apply` | Shows the plan again, asks "yes", then makes the changes |
| `terraform destroy` | Deletes everything this project created |

Also handy: `terraform fmt`, `terraform validate`, `terraform output`.
