resource "proxmox_virtual_environment_container" "debian_container" {
  description = var.container.description

  node_name = var.node_name
  vm_id     = var.container.vm_id

  unprivileged = var.container.unprivileged

  features {
    nesting = var.container.nesting
  }

  initialization {
    hostname = var.container.hostname

    ip_config {
      ipv4 {
        address = "dhcp"
      }
    }

    user_account {
      keys = [var.ssh_public_key]
    }
  }

  network_interface {
    bridge       = var.container.bridge
    name         = "eth0"
    host_managed = true
    vlan_id      = var.container.vlan_id
    firewall     = var.container.firewall
  }

  disk {
    datastore_id = var.container.datastore_id
    size         = var.container.disk_size
  }

  operating_system {
    template_file_id = proxmox_download_file.this["debian_trixie_lxc"].id
    type             = var.container.os_type
  }
}
