resource "proxmox_virtual_environment_container" "this" {
  for_each = var.containers

  description = each.value.description

  node_name = var.node_name
  vm_id     = each.value.vm_id

  unprivileged = each.value.unprivileged

  features {
    nesting = each.value.nesting
  }

  initialization {
    hostname = each.value.hostname

    ip_config {
      ipv4 {
        address = "dhcp"
      }
    }

    user_account {
      keys = each.value.ssh_public_key != null ? [each.value.ssh_public_key] : []
    }
  }

  network_interface {
    bridge       = each.value.bridge
    name         = "eth0"
    host_managed = true
    vlan_id      = each.value.vlan_id
    firewall     = each.value.firewall
  }

  disk {
    datastore_id = each.value.datastore_id
    size         = each.value.disk_size
  }

  operating_system {
    template_file_id = each.value.template_file_id
    type             = each.value.os_type
  }
}
