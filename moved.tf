moved {
  from = proxmox_virtual_environment_container.debian_container
  to   = proxmox_virtual_environment_container.this["debian-container"]
}
