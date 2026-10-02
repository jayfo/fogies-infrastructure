locals {
  admin_username = "fogies-infrastructure-admin"
}

# Accounts are created using access-key.create, then imported to Terraform.
# import {
#   to = aws_iam_user.admin
#   id = local.admin_username
# }

# Do not allow destroy of the account.
# Instead, it would need to be removed from Terraform,
# then deleted using access-key.delete.
# removed {
#   from = aws_iam_user.admin
#
#   lifecycle {
#     destroy = false
#   }
# }

resource "aws_iam_user" "admin" {
  name = local.admin_username

  lifecycle {
    prevent_destroy = true
  }
}

module "admin_permissions" {
  source = "git::https://github.com/fogies/pyfogies.git//terraform/access_key_permissions?ref=${var.pyfogies_version}"

  username = local.admin_username

  policies = ["arn:aws:iam::aws:policy/AdministratorAccess"]
}
