# Delegate pyfogies-tests.fogies.org to the hosted zone in pyfogies-tests.
# See terraform/pyfogies-tests/infrastructure/hosted_zone.tf.
resource "aws_route53_record" "pyfogies_tests_delegation" {
  zone_id = module.hosted_zone["fogies.org"].zone_id
  name    = "pyfogies-tests.fogies.org"
  type    = "NS"
  ttl     = 3600
  records = [
    "ns-1404.awsdns-47.org",
    "ns-1832.awsdns-37.co.uk",
    "ns-491.awsdns-61.com",
    "ns-998.awsdns-60.net",
  ]
}
