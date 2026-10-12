locals {
  claude_sync_people = ["jayfo"]
}

module "claude_sync" {
  for_each = toset(local.claude_sync_people)
  source   = "git::https://github.com/fogies/pyfogies.git//terraform/claude_sync?ref=${var.pyfogies_version}"

  name = "claude-sync-${each.key}"
}
