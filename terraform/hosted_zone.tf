locals {
  hosted_zones = {
    "tractdb.org" = {
      create_zone = true
    }
  }
}

module "hosted_zone" {
  for_each = local.hosted_zones
  source   = "git::https://github.com/fogies/pyfogies.git//terraform/hosted_zone?ref=${var.pyfogies_version}"

  zone_name   = each.key
  create_zone = each.value.create_zone
  tags        = var.tags

  providers = {
    aws           = aws
    aws.us_east_1 = aws.us_east_1
  }
}
