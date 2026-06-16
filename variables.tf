variable "proxmox_endpoint" {
  description = "Proxmox VE API endpoint URL, e.g. https://<YOUR_PROXMOX_IP>:8006/"
  type        = string
}

variable "proxmox_api_token" {
  description = "Proxmox VE API token in the form user@realm!tokenname=uuid"
  type        = string
  sensitive   = true
}

variable "proxmox_insecure" {
  description = "Skip TLS certificate verification for the Proxmox API"
  type        = bool
  default     = false
}

variable "node_name" {
  description = "Proxmox node name where resources are deployed"
  type        = string
  default     = "pve"
}

variable "containers" {
  description = "Map of LXC container configurations, keyed by an arbitrary name"
  type = map(object({
    vm_id            = number
    hostname         = string
    description      = optional(string, "Managed by Terraform")
    unprivileged     = optional(bool, true)
    nesting          = optional(bool, true)
    bridge           = optional(string, "vmbr0")
    vlan_id          = optional(number, 10)
    firewall         = optional(bool, true)
    datastore_id     = optional(string, "local-lvm")
    disk_size        = optional(number, 4)
    template_file_id = string
    os_type          = string
    ssh_public_key   = optional(string)
  }))
}

variable "download_files" {
  description = "Map of Proxmox download_file resources"
  type = map(object({
    content_type       = string
    datastore_id       = string
    file_name          = string
    url                = string
    checksum           = string
    checksum_algorithm = string
  }))
}
