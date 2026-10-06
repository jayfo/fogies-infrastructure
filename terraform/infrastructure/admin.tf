locals {
  admin_username = "fogies-infrastructure-admin"
}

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

  # The permissions module looks the user up by name, so wait until it exists.
  depends_on = [aws_iam_user.admin]
}
