#!/usr/bin/env python3
"""Generate moved.tf entries from terraform.tfvars map keys."""

import re
import sys
from pathlib import Path

try:
    import hcl2
except ImportError as exc:
    print(
        "ERROR: python-hcl2 is not available. "
        "On NixOS run: nix-shell -p python312Packages.python-hcl2",
        file=sys.stderr,
    )
    raise

REPO_ROOT = Path(__file__).resolve().parent.parent
TFVARS_PATH = REPO_ROOT / "terraform.tfvars"
MOVED_TF_PATH = REPO_ROOT / "moved.tf"

RESOURCE_TYPES = {
    "download_files": "proxmox_download_file",
    "containers": "proxmox_virtual_environment_container",
}


def load_tfvars(path: Path) -> dict:
    if not path.is_file():
        print(f"ERROR: {path} not found", file=sys.stderr)
        sys.exit(1)
    with path.open("r", encoding="utf-8") as fh:
        return hcl2.load(fh)


def legacy_name(key: str) -> str:
    """Normalize a map key into a valid Terraform bare identifier.

    Terraform identifiers may contain letters, digits, and underscores, and
    may not start with a digit. This mirrors the legacy resource naming used
    before resources were collected into a ``for_each`` map.
    """
    normalized = re.sub(r"[^A-Za-z0-9_]", "_", key).replace("-", "_")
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
    r"moved\s*\{\s*from\s*=\s*(?P<from>\S+)\s*to\s*=\s*(?P<to>\S+?)\s*\}",
    re.DOTALL,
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
    tfvars = load_tfvars(TFVARS_PATH)
    expected = expected_moves(tfvars)
    existing = existing_moves(MOVED_TF_PATH)

    missing = expected - existing
    stale = existing - expected

    if missing:
        print(f"Appending {len(missing)} missing moved block(s) to {MOVED_TF_PATH}")
        with MOVED_TF_PATH.open("a", encoding="utf-8") as fh:
            for from_addr, to_addr in sorted(missing):
                fh.write(format_move(from_addr, to_addr))
    else:
        print(f"No missing moved blocks in {MOVED_TF_PATH}")

    if stale:
        print("\nWARNING: The following moved blocks may be stale:", file=sys.stderr)
        for from_addr, to_addr in sorted(stale):
            print(f"  from = {from_addr}\n  to   = {to_addr}", file=sys.stderr)

    return 0


if __name__ == "__main__":
    sys.exit(main())
