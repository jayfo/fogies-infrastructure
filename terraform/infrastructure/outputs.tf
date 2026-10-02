output "hosted_zones" {
  description = "Route 53 hosted zones by domain name."
  value = {
    for zone_name, hosted_zone in module.hosted_zone : zone_name => {
      zone_id      = hosted_zone.zone_id
      zone_name    = hosted_zone.zone_name
      name_servers = hosted_zone.name_servers
    }
  }
}
