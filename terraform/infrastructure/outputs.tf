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

output "claude_sync" {
  description = "claude-sync buckets, region and IAM user by person, for the claude-sync secrets file."
  value = {
    for person, claude_sync in module.claude_sync : person => {
      bucket           = claude_sync.bucket
      deletions_bucket = claude_sync.deletions_bucket
      region           = claude_sync.region
      user_name        = claude_sync.user_name
    }
  }
}
