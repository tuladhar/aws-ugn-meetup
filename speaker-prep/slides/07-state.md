# Slide 7: State, Terraform's memory

- `terraform.tfstate` maps each block in your code to a real AWS resource ID
- Plan compares three things: your code, the state, and what's really in AWS
- State can hold secrets: **never commit it to Git**
- In teams, store it remotely: an S3 backend with locking

Bridge line: "Lose the state and Terraform forgets it built anything."
