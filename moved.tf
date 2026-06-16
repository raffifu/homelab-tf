moved {
  from = proxmox_download_file.debian_13_20260601_qcow2
  to   = proxmox_download_file.this["debian_13_20260601_qcow2"]
}

moved {
  from = proxmox_download_file.debian_trixie_lxc
  to   = proxmox_download_file.this["debian_trixie_lxc"]
}

moved {
  from = proxmox_virtual_environment_container.debian_container
  to   = proxmox_virtual_environment_container.this["debian-container"]
}
