# homelab

Proxmox VE homelab infrastructure as code, managed with OpenTofu.

## Stack

- **OpenTofu** (`tofu`) — Terraform-compatible IaC tool.
- **bpg/proxmox** provider — manage Proxmox VE resources.
  Provider docs: https://registry.terraform.io/providers/bpg/proxmox/latest/docs

> This project uses `tofu`, not `terraform`.

## Quickstart

```bash
# 1. Copy example files and fill in your values
cp .env.example .env
cp terraform.tfvars.example terraform.tfvars

# 2. Load secrets into environment variables
source .env

# 3. Initialize OpenTofu (commits the lockfile)
tofu init

# 4. Preview changes
tofu plan

# 5. Apply changes
tofu apply
```

## Project layout

| File | Role |
|------|------|
| `providers.tf` | Provider block and `terraform { required_providers { ... } }` configuration. |
| `variables.tf` | Variables for Proxmox endpoint, API token, node name, containers, and download files. |
| `lxc.tf` | `proxmox_virtual_environment_container` resources created via `for_each = var.containers`. |
| `downloads.tf` | `proxmox_download_file` resources created via `for_each = var.download_files`. |
| `moved.tf` | State move blocks for renamed resources. |
| `terraform.tfvars` | Local variable values (not committed). |
| `.env` | Local shell environment with `TF_VAR_proxmox_api_token` (not committed). |
| `.terraform.lock.hcl` | OpenTofu provider lockfile; should be committed. |

## Making changes

1. Edit `terraform.tfvars` or relevant `.tf` files.
2. Format and validate:
   ```bash
   tofu fmt
   tofu validate
   ```
3. Review the plan:
   ```bash
   tofu plan
   ```
4. Apply if the plan looks correct:
   ```bash
   tofu apply
   ```

## Secrets & state

The following are gitignored and must stay local:

- `.env`
- `*.tfvars`
- `*.tfstate` and `*.tfstate.*`
- `.terraform/`

The provider lockfile `.terraform.lock.hcl` should be committed so provider versions stay consistent across machines.

Keep backups of your state file (`terraform.tfstate`) if you are not using remote state.

## Why OpenTofu?

OpenTofu is an open-source, community-governed IaC tool that remains compatible with the Terraform workflow. Commands and configuration are the same as Terraform, but the binary used here is `tofu`.
