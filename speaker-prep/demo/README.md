# Demo: a web server on AWS with Terraform

What it builds in `ap-south-1` (Mumbai), using the default VPC:

- A security group that allows HTTP in (port 80) and all traffic out
- A `t3.micro` EC2 instance on Amazon Linux 2023 that serves one HTML page with `var.message`

Files: `versions.tf` (Terraform and provider), `variables.tf` (inputs), `main.tf` (resources), `user_data.sh.tftpl` (boot script), `outputs.tf` (the URL).

Cost: a few cents if destroyed the same evening. Always run step 7.

## Runbook (Write → Init → Plan → Apply → Verify → Modify → Destroy)

**1. Write.** Walk through the files: provider, a data source, resources, a variable, an output.

**2. Init.** Downloads the AWS provider and creates `.terraform.lock.hcl`.

```sh
terraform init
```

**3. Plan.** Expect `Plan: 4 to add, 0 to change, 0 to destroy.` Point out `+` (create) and `(known after apply)`.

```sh
terraform plan
```

**4. Apply.** Takes about 30 seconds. Show `terraform.tfstate` once it finishes: this is how Terraform remembers what it built.

```sh
terraform apply
```

**5. Verify.** Give the instance about 30 seconds to boot. Then open the URL in a browser and show the instance in the EC2 console.

```sh
terraform output url
curl "$(terraform output -raw url)"
```

**6. Modify.** Two changes, to show the two kinds of update:

- **In-place (`~`).** In `main.tf`, add `Event = "Dec 10 meetup"` to the instance `tags`, then run `terraform apply`. The plan shows `1 to change`.
- **Replace (`-/+`).** Change the message from the command line. The plan shows `1 to add, 1 to destroy` because `user_data` forces a new instance. The public IP changes, so verify again.

```sh
terraform apply -var 'message=Namaste from Terraform!'
```

**7. Destroy.** Expect `4 to destroy`. Refresh the EC2 console to show the instance terminating.

```sh
terraform destroy
```

## Before the talk

- [ ] Do a full dry run the day before, ending with `terraform destroy`
- [ ] Run `terraform init` at the venue before the session, so the provider download doesn't happen live
- [ ] Use a demo-only AWS profile; don't show credentials or `~/.aws` on screen
- [ ] Turn up the terminal font size; run `export TF_CLI_ARGS="-no-color"` if colors are hard to read on the projector
- [ ] Record the dry run as a fallback in case the venue Wi-Fi fails
- [ ] Check after the talk that nothing is left running: `terraform state list` should print nothing
