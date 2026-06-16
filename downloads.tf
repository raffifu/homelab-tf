resource "proxmox_download_file" "this" {
  for_each = var.download_files

  content_type       = each.value.content_type
  datastore_id       = each.value.datastore_id
  file_name          = each.value.file_name
  node_name          = var.node_name
  url                = each.value.url
  checksum           = each.value.checksum
  checksum_algorithm = each.value.checksum_algorithm
}
