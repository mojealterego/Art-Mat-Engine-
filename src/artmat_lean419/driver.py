"""Deterministic Art-Mat Lean 4.19.0-compatible F2 driver.

The driver deliberately has a narrow, explicit profile.  It validates the F2
Lean source contract and delegates semantic checking to the independent finite
kernel.  It is not a general Lean compiler and never reports a full Lean build.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import sys
from pathlib import Path
from typing import Any

from artmat_formal_f2 import verify


PROFILE_VERSION = "4.19.0-artmat-f2.1"
UPSTREAM_CONTRACT = "leanprover/lean4:v4.19.0"


def _read_manifest(path: Path) -> dict[str, Any]:
    values: dict[str, Any] = {}
    section: str | None = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        if line.startswith("[") and line.endswith("]"):
            section = line[1:-1]
            values[section] = {}
            continue
        key, separator, value = line.partition("=")
        if not separator:
            raise ValueError(f"invalid manifest line: {raw}")
        value = value.strip().strip('"')
        target = values if section is None else values[section]
        target[key.strip()] = value
    return values


def compile_f2(root: Path) -> dict[str, Any]:
    root = root.resolve()
    manifest_path = root / "lean/artmat-lean419.toml"
    source_path = root / "lean/ArtMatEngine/GeneralPP.lean"
    toolchain_path = root / "lean/lean-toolchain"
    manifest = _read_manifest(manifest_path)
    pinned = toolchain_path.read_text(encoding="utf-8").strip()
    if pinned != UPSTREAM_CONTRACT:
        raise AssertionError(f"unexpected pinned contract: {pinned}")
    semantic = verify(root)
    source_hash = hashlib.sha256(source_path.read_bytes()).hexdigest()
    artifact = {
        "artifact_schema": 1,
        "artifact_kind": "artmat-lean419-f2-proof-receipt",
        "profile_version": PROFILE_VERSION,
        "upstream_contract": UPSTREAM_CONTRACT,
        "source": str(source_path.relative_to(root)),
        "source_sha256": source_hash,
        "semantic_report": semantic,
        "host": {"python": platform.python_version(), "platform": platform.platform()},
        "status": "PASS-SIM",
        "full_lean_compiler": False,
    }
    if manifest.get("version") != PROFILE_VERSION:
        raise AssertionError("manifest/profile version mismatch")
    if manifest.get("upstream_contract") != UPSTREAM_CONTRACT:
        raise AssertionError("manifest/upstream contract mismatch")
    return artifact


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Art-Mat Lean 4.19.0-compatible F2 driver")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--receipt", type=Path)
    args = parser.parse_args(argv)
    receipt = compile_f2(args.root)
    encoded = json.dumps(receipt, indent=2, sort_keys=True)
    print(encoded)
    if args.receipt:
        args.receipt.parent.mkdir(parents=True, exist_ok=True)
        args.receipt.write_text(encoded + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
