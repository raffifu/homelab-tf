# README.md and AGENTS.md Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use `superpowers:subagent-driven-development` (recommended) or `superpowers:executing-plans` to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Create `README.md` (concise maintainer reference) and `AGENTS.md` (coding-agent handbook) for the OpenTofu/Proxmox homelab repo, explicitly stating OpenTofu usage and including a provider documentation link.

**Architecture:** Two focused Markdown files live at the repo root. `README.md` targets humans running the project; `AGENTS.md` targets future coding agents with conventions, boundaries, and safety rules. No code changes to `.tf` files.

**Tech Stack:** Markdown, OpenTofu (`tofu`), bpg/proxmox provider.

---

## File Structure

| File | Responsibility |
|---|---|
| `README.md` | Concise maintainer reference: purpose, stack, quickstart, layout, change workflow, secrets/state note, why OpenTofu. |
| `AGENTS.md` | Agent handbook: project scope, tooling (`tofu`), provider docs link, file conventions, state safety, change workflow, Proxmox notes, pitfalls. |

---

### Task 1: Write README.md

**Files:**
- Create: `/home/raffifu/code/homelab/README.md`

- [ ] **Step 1: Create `README.md` with the following content**

```markdown
# homelab

Proxmox VE homelab infrastructure as code, managed with OpenTofu.

## Stack

- [OpenTofu](https://opentofu.org/) (`tofu`) — IaC engine (Terraform-compatible, open source).
- [bpg/proxmox](https://registry.terraform.io/providers/bpg/proxmox/latest/docs) provider — Proxmox VE resources.

This project uses `tofu`, not `terraform`.

## Quickstart

```bash
# 1. Copy and fill in secrets
cp .env.example .env
cp terraform.tfvars.example terraform.tfvars

# 2. Load the API token into the OpenTofu environment
source .env

# 3. Initialise and plan
tofu init
tofu plan

# 4. Apply
tofu apply
```

## Project layout

| File | Purpose |
|---|---|
| `providers.tf` | Proxmox provider and required providers block. |
| `variables.tf` | Input variables for Proxmox endpoint, API token, node, containers, and download files. |
| `lxc.tf` | `proxmox_virtual_environment_container` resources. |
| `downloads.tf` | `proxmox_download_file` resources for templates and images. |
| `moved.tf` | State move blocks for renamed resources. |
| `terraform.tfvars` | Secret runtime variable values (gitignored). |
| `.env` | Shell exports, including `TF_VAR_proxmox_api_token` (gitignored). |

## Making changes

1. Edit `terraform.tfvars` for container/download file changes.
2. Edit `.tf` files for structural changes (variables, resources, providers).
3. Run `tofu fmt` and `tofu validate`.
4. Run `tofu plan` and review the diff.
5. Run `tofu apply`.

## Secrets & state

- Never commit `.env`, `terraform.tfvars`, `*.tfstate`, or `.terraform/`.
- `.terraform.lock.hcl` **should** be committed for reproducible provider versions.
- State is currently local (`terraform.tfstate`). Keep backups.

## Why OpenTofu?

This project standardises on OpenTofu for a fully open-source, community-governed IaC workflow. Commands and syntax are compatible with Terraform, but all operations use `tofu`.
```

- [ ] **Step 2: Validate Markdown renders without broken headings**

Run: `python3 -c "import pathlib; print(pathlib.Path('README.md').read_text())"`
Expected: Content prints correctly.

- [ ] **Step 3: Commit**

```bash
git add README.md
git commit -m "docs: add README.md with OpenTofu quickstart and change workflow"
```

---

### Task 2: Write AGENTS.md

**Files:**
- Create: `/home/raffifu/code/homelab/AGENTS.md`

- [ ] **Step 1: Create `AGENTS.md` with the following content**

```markdown
# Agent Guide

This file is for coding assistants working on the homelab repository.

## What this repo is

A small Proxmox VE infrastructure-as-code project. It declaratively manages LXC containers and downloaded template/image files on a single Proxmox node using OpenTofu.

## What this repo is not

- A multi-node Proxmox cluster manager.
- A VM (KVM) management project — only LXC containers.
- A CI/CD pipeline repository.
- A general-purpose Terraform module published to a registry.

## Tooling

- **Always use `tofu`, never `terraform`.** This project uses OpenTofu.
- Keep `.terraform.lock.hcl` committed after provider changes.
- Do not rewrite the lockfile unless you are intentionally upgrading providers.

## Provider documentation

- bpg/proxmox provider docs: https://registry.terraform.io/providers/bpg/proxmox/latest/docs

## File conventions

- Keep `.tf` files small and responsibility-focused:
  - `providers.tf` — provider configuration only.
  - `variables.tf` — input variable declarations only.
  - `lxc.tf` — LXC container resources only.
  - `downloads.tf` — download file resources only.
  - `moved.tf` — state move blocks only.
- `terraform.tfvars` is gitignored and contains runtime secrets/values. Never commit it.
- `.env` is gitignored and exports `TF_VAR_proxmox_api_token`. Never commit it.
- Use the `TF_VAR_*` environment variable pattern for sensitive values; do not hard-code secrets in `.tf` files.

## State handling

- Do not delete `terraform.tfstate` or `terraform.tfstate.backup`.
- Do not commit state files to git.
- Use `tofu state` subcommands only when necessary and after confirming with the user.
- If renaming resources, prefer `moved {}` blocks (see `moved.tf`) to preserve state.

## Making changes

1. Read the example files (`.env.example`, `terraform.tfvars.example`) before editing live files.
2. Run `tofu fmt` to normalise formatting.
3. Run `tofu validate` to catch syntax errors.
4. Run `tofu plan` and show the diff to the user before applying.
5. Ask the user before running `tofu apply` or any state-modifying command.
6. Do not run destructive operations (`tofu destroy`, resource removals that delete data) without explicit user confirmation.

## Proxmox-specific notes

- `node_name` defaults to `"pve"`; change it in `terraform.tfvars` if your node is named differently.
- Container `template_file_id` values must match files already downloaded to Proxmox or managed by `downloads.tf`.
- `moved.tf` exists because some resources were renamed from flat names to `for_each` maps. Do not remove it.

## Common pitfalls / safety rules

- Do not hard-code Proxmox API tokens in `.tf` files or commit them.
- Do not commit `.terraform/` cache.
- Do not assume the default Proxmox node is `pve` without checking `terraform.tfvars`.
- When adding a new container, ensure `vm_id` is unique on the node.
- Run `tofu plan` before every apply.
```

- [ ] **Step 2: Validate Markdown renders without broken headings**

Run: `python3 -c "import pathlib; print(pathlib.Path('AGENTS.md').read_text())"`
Expected: Content prints correctly.

- [ ] **Step 3: Commit**

```bash
git add AGENTS.md
git commit -m "docs: add AGENTS.md with OpenTofu conventions and provider docs link"
```

---

## Self-Review

- **Spec coverage:** README covers quickstart, layout, changes, secrets/state, and OpenTofu statement. AGENTS.md covers tooling, provider docs, conventions, state safety, change workflow, Proxmox notes, and pitfalls. All requirements met.
- **Placeholder scan:** No TBD/TODO/“fill in details” remain. All code/content blocks are complete.
- **Type consistency:** N/A — Markdown-only plan.
