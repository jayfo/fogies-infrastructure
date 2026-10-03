module "hosted_zone" {
  source = "git::https://github.com/fogies/pyfogies.git//terraform/hosted_zone?ref=${var.pyfogies_version}"

  zone_name = "pyfogies-tests.fogies.org"
  mode      = "delegated"

  providers = {
    aws           = aws
    aws.us_east_1 = aws
  }
}
