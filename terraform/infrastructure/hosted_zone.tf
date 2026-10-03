locals {
  hosted_zones = {
    "fogies.org" = {
      mode = "registered"
    }
  }
}

module "hosted_zone" {
  for_each = local.hosted_zones
  source   = "git::https://github.com/fogies/pyfogies.git//terraform/hosted_zone?ref=${var.pyfogies_version}"

  zone_name = each.key
  mode      = each.value.mode

  providers = {
    aws           = aws
    aws.us_east_1 = aws.us_east_1
  }
}
