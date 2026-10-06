locals {
  claude_sync_people = ["jayfo"]
}

module "claude_sync" {
  for_each = toset(local.claude_sync_people)
  source   = "./claude_sync"

  name             = "claude-sync-${each.key}"
  pyfogies_version = var.pyfogies_version
}
