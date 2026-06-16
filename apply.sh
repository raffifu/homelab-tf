#! /usr/bin/env nix-shell
#! nix-shell -i bash -p hcl2json

set -euo pipefail

SCRIPT_DIR=$(pwd)

if [ ! -f "${SCRIPT_DIR}/terraform.tfvars" ]; then
  echo "ERROR: terraform.tfvars not found in ${SCRIPT_DIR}" >&2
  exit 1
fi

if [ ! -f "${SCRIPT_DIR}/.env" ]; then
  echo "ERROR: .env not found in ${SCRIPT_DIR}" >&2
  exit 1
fi

echo "==> Parsing terraform.tfvars"
hcl2json "${SCRIPT_DIR}/terraform.tfvars" > "${SCRIPT_DIR}/terraform.tfvars.json"

echo "==> Generating moved.tf"
${SCRIPT_DIR}/scripts/generate_moved.py

rm "${SCRIPT_DIR}/terraform.tfvars.json"

echo "==> Running tofu plan && tofu apply"
source "${SCRIPT_DIR}/.env"
tofu plan
tofu apply
