#! /usr/bin/env nix-shell
#! nix-shell -i python3 -p python3
"""Generate moved.tf entries from terraform.tfvars map keys."""

import argparse
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TFVARS_PATH = REPO_ROOT / "terraform.tfvars.json"
MOVED_TF_PATH = REPO_ROOT / "moved.tf"

RESOURCE_TYPES = {
    "download_files": "proxmox_download_file",
    "containers": "proxmox_virtual_environment_container",
}


def load_tfvars(path: Path) -> dict:
    if not path.is_file():
        print(f"ERROR: {path} not found", file=sys.stderr)
        sys.exit(1)

    with open(path, "r") as f:
        tfvars = f.read()
        return json.loads(tfvars)


def legacy_name(key: str) -> str:
    """Normalize a map key into a valid Terraform bare identifier.

    Terraform identifiers may contain letters, digits, and underscores, and
    may not start with a digit. This mirrors the legacy resource naming used
    before resources were collected into a ``for_each`` map.
    """
    normalized = re.sub(r"[^A-Za-z0-9_]", "_", key)
    if normalized and normalized[0].isdigit():
        normalized = "_" + normalized
    return normalized


def expected_moves(tfvars: dict) -> set[tuple[str, str]]:
    moves: set[tuple[str, str]] = set()
    for var_name, resource_type in RESOURCE_TYPES.items():
        for key in tfvars.get(var_name, {}):
            moves.add(
                (
                    f"{resource_type}.{legacy_name(key)}",
                    f'{resource_type}.this["{key}"]',
                )
            )
    return moves


MOVED_BLOCK_RE = re.compile(
    r"^\s*moved\s*\{\s*"
    r"from\s*=\s*(?P<from>[^\s\}]+)\s+"
    r"to\s*=\s*(?P<to>[^\s\}]+)\s*"
    r"\}",
    re.MULTILINE | re.DOTALL,
)


def existing_moves(path: Path) -> set[tuple[str, str]]:
    if not path.is_file():
        return set()
    text = path.read_text(encoding="utf-8")
    return {(m.group("from"), m.group("to")) for m in MOVED_BLOCK_RE.finditer(text)}


def format_move(from_addr: str, to_addr: str) -> str:
    return f"""moved {{
  from = {from_addr}
  to   = {to_addr}
}}
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate moved.tf entries.")
    parser.add_argument(
        "--dry-run", action="store_true", help="Print changes without writing."
    )
    args = parser.parse_args()

    tfvars = load_tfvars(TFVARS_PATH)
    expected = expected_moves(tfvars)
    existing = existing_moves(MOVED_TF_PATH)

    missing = expected - existing
    stale = existing - expected

    if missing:
        if args.dry_run:
            print("Would append the following moved blocks:")
        else:
            print(f"Appending {len(missing)} missing moved block(s) to {MOVED_TF_PATH}")

        for from_addr, to_addr in sorted(missing):
            print(format_move(from_addr, to_addr), end="")

        if not args.dry_run:
            with open(MOVED_TF_PATH, "a") as f:
                f.write("\n")

                for from_addr, to_addr in sorted(missing):
                    f.write(format_move(from_addr, to_addr))

    else:
        print("No missing moved blocks.")

    if stale:
        print("\nWARNING: The following moved blocks may be stale:", file=sys.stderr)
        for from_addr, to_addr in sorted(stale):
            print(f"  from = {from_addr}\n  to   = {to_addr}", file=sys.stderr)

    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
