# README.md and AGENTS.md Design

## Goal

Create two concise, focused documents for the homelab OpenTofu/Proxmox project:

- `README.md` — maintainer reference for running the project with OpenTofu.
- `AGENTS.md` — coding-agent handbook covering IaC conventions, project boundaries, provider documentation, and per-agent instructions.

## Requirements

- State that the project uses OpenTofu (`tofu`) instead of Terraform.
- Include how to implement changes.
- README tone: concise maintainer reference.
- AGENTS.md: full context (conventions + boundaries + agent instructions).
- No detailed Terraform→OpenTofu migration guide.
- Add bpg/proxmox provider documentation link: https://registry.terraform.io/providers/bpg/proxmox/latest/docs

## README.md Structure

1. **Title and one-line purpose**
2. **Stack**: OpenTofu + bpg/proxmox provider
3. **Quickstart**: `cp .env.example .env`, `cp terraform.tfvars.example terraform.tfvars`, edit both, `source .env`, `tofu init/plan/apply`
4. **Project layout**: files and their roles
5. **Making changes**: edit tfvars/resources, run `tofu plan`, apply
6. **Secrets & state**: what is gitignored, what must never be committed
7. **Why OpenTofu?**: short note

## AGENTS.md Structure

1. **What this repo is / is not**
2. **Tooling**: always use `tofu`, never `terraform`; lockfile handling
3. **Provider docs**: https://registry.terraform.io/providers/bpg/proxmox/latest/docs
4. **File conventions**: small `.tf` files, secret gitignored tfvars, env-based API token via `TF_VAR_proxmox_api_token`
5. **State handling**: do not delete state, do not commit state, use `tofu state` cautiously
6. **Making changes workflow**: read examples, ask before destructive ops, validate with `tofu fmt`, `tofu validate`, `tofu plan`
7. **Proxmox-specific notes**: node name, container template IDs, `moved.tf`
8. **Common pitfalls / safety rules**

## Out of Scope

- Detailed Terraform→OpenTofu migration guide.
- Visual diagrams.
- CI/CD pipelines.
- Testing framework setup.

## Approved By

User.
