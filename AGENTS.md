# Agent Handbook

Guidelines for AI agents and contributors working on this repository.

## What this repo is

This is a small Proxmox VE homelab Infrastructure-as-Code (IaC) project. It manages LXC containers and downloaded template/image files on a single Proxmox node using OpenTofu.

## What this repo is not

- Not a multi-node Proxmox cluster manager.
- Not a VM (KVM) project — it only manages LXC containers.
- Not a CI/CD repository.
- Not a published Terraform module registry.

## Tooling

- Always use `tofu`, never `terraform`.
- Keep `.terraform.lock.hcl` committed after provider changes.
- Do not rewrite the lockfile unless upgrading providers intentionally.

## Provider documentation

The project uses the `bpg/proxmox` provider. Documentation is available at:
https://registry.terraform.io/providers/bpg/proxmox/latest/docs

## File conventions

- Keep `.tf` files small and responsibility-focused. Existing files include:
  - `providers.tf`
  - `variables.tf`
  - `lxc.tf`
  - `downloads.tf`
  - `moved.tf`
- `terraform.tfvars` and `.env` are gitignored and must never be committed.
- Use `TF_VAR_*` environment variables for secrets.

## State handling

- Do not delete or commit `terraform.tfstate` or `terraform.tfstate.backup`.
- Use `tofu state` cautiously and always confirm with the user first.
- Prefer `moved {}` blocks for resource renames to preserve state.

## Making changes workflow

1. Read the example files (`.env.example`, `terraform.tfvars.example`) for required variables.
2. Run `tofu fmt`.
3. Run `tofu validate`.
4. Run `tofu plan` and show the diff.
5. Ask the user before running `tofu apply` or any state-modifying command.
6. Do not perform destructive operations without explicit confirmation.

Alternatively, run `./script.sh` to regenerate `moved.tf` and apply changes in one step
(after ensuring `terraform.tfvars` and `.env` are present).

## Proxmox-specific notes

- `node_name` defaults to `"pve"`.
- Container `template_file_id` must match downloaded/managed files.
- `moved.tf` preserves state for renamed resources.

## Common pitfalls / safety rules

- Do not hard-code API tokens or passwords.
- Do not commit `.terraform/`.
- Do not assume the default Proxmox node when defining resources.
- Ensure every container has a unique `vm_id`.
- Run `tofu plan` before every `tofu apply`.
- Do not commit `docs/superpowers`
