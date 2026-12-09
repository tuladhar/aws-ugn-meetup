# Slide 11: Good habits from day one

- Keep your `.tf` files in Git. Every change goes through a pull request
- Never commit state, `.terraform/` or credentials. Use a `.gitignore`
- Use remote state (S3) once more than one person works on it
- Pin provider versions and commit `.terraform.lock.hcl`
- Tag everything (`default_tags`) so you can tell who owns what and what it costs
- Run `plan` in CI, and `apply` only after review
- Always `destroy` what you are only practising with. Set an AWS Budget alert
