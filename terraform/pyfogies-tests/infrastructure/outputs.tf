output "hosted_zone" {
  description = "Route 53 hosted zone for pyfogies-tests.fogies.org."
  value = {
    zone_id      = module.hosted_zone.zone_id
    zone_name    = module.hosted_zone.zone_name
    name_servers = module.hosted_zone.name_servers
  }
}
