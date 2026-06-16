#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [ ! -f "${SCRIPT_DIR}/terraform.tfvars" ]; then
  echo "ERROR: terraform.tfvars not found in ${SCRIPT_DIR}" >&2
  exit 1
fi

if [ ! -f "${SCRIPT_DIR}/.env" ]; then
  echo "ERROR: .env not found in ${SCRIPT_DIR}" >&2
  exit 1
fi

echo "==> Generating moved.tf"
python3 "${SCRIPT_DIR}/scripts/generate_moved.py"

echo "==> Running tofu plan && tofu apply"
source "${SCRIPT_DIR}/.env"
tofu plan
tofu apply
