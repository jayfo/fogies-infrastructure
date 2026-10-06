variable "name" {
  description = "Base name for claude-sync resources. Names the IAM user, and prefixes the bucket name."
  type        = string
}

# Pins the git ref for any module sourced from pyfogies; resolved at init
# time via -var-file, since a module source must be a literal or, as of
# Terraform 1.15+, a `const = true` variable.
variable "pyfogies_version" {
  description = "Git ref of the pyfogies release to source Terraform modules from."
  type        = string
  const       = true
}
