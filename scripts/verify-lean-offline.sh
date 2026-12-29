#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LEAN_DIR="$ROOT_DIR/lean"
EXPECTED_TOOLCHAIN="leanprover/lean4:v4.19.0"
EXPECTED_LEAN_VERSION="Lean (version 4.19.0"

export PATH="${HOME}/.elan/bin:${PATH}"

if [[ "${1:-}" != "--inside-offline" ]]; then
  if ! command -v unshare >/dev/null 2>&1; then
    echo "ERROR: unshare is required to prove this build runs without network access." >&2
    exit 2
  fi
  exec unshare -n -- bash "$0" --inside-offline
fi

cd "$LEAN_DIR"
actual_toolchain="$(cat lean-toolchain)"
if [[ "$actual_toolchain" != "$EXPECTED_TOOLCHAIN" ]]; then
  echo "ERROR: expected $EXPECTED_TOOLCHAIN, found $actual_toolchain" >&2
  exit 3
fi
if ! command -v lean >/dev/null 2>&1 || ! lean --version | grep -Fq "$EXPECTED_LEAN_VERSION"; then
  echo "ERROR: Lean 4.19.0 is not installed or is not the active toolchain." >&2
  lean --version >&2 || true
  exit 4
fi
if [[ ! -f lake-manifest.json ]]; then
  echo "ERROR: checked-in lake-manifest.json is missing." >&2
  exit 5
fi

python3 - <<'PY'
import json
from pathlib import Path
manifest = json.loads(Path("lake-manifest.json").read_text())
if manifest.get("name") != "artMatEngine":
    raise SystemExit("ERROR: unexpected Lake package name")
if manifest.get("packages") != []:
    raise SystemExit("ERROR: offline Lean project must not have external Lake packages")
lakefile = Path("lakefile.lean").read_text()
if "require " in lakefile:
    raise SystemExit("ERROR: lakefile.lean declares an external package")
PY

echo "OFFLINE MODE: network namespace disabled"
echo "LEAN TOOLCHAIN: $actual_toolchain"
echo "LAKE: $(lake --version)"
lake clean
lake build

audit_file="$(mktemp)"
trap 'rm -f "$audit_file"' EXIT
cat > "$audit_file" <<'LEAN'
import ArtMatEngine
#print axioms ArtMatEngine.heyting_adjunction
#print axioms ArtMatEngine.atomCount_le_size
#print axioms ArtMatEngine.fKn_eq_top_iff
#print axioms ArtMatEngine.s2_pp_total_unique
#print axioms ArtMatEngine.s2_C_is_closed
#print axioms ArtMatEngine.s2_theta_is_congruence_on_C
#print axioms ArtMatEngine.s2_theta_not_congruence_on_A
#print axioms ArtMatEngine.s2_quotient_obstruction
#print axioms ArtMatEngine.s3_heyting_adjunction
#print axioms ArtMatEngine.s3_sigma_preserves_heyting_signature
#print axioms ArtMatEngine.uniquely_defined_operation_commutes
#print axioms ArtMatEngine.s3_no_pp_operation_with_corollary_values
LEAN
audit_output="$(lake env lean "$audit_file" 2>&1)"
printf '%s\n' "$audit_output"
if grep -Fq "Classical.choice" <<<"$audit_output"; then
  echo "ERROR: proof audit found Classical.choice." >&2
  exit 6
fi
if grep -RniE '(^|[[:space:]])(sorry|admit)([[:space:]]|$)|^[[:space:]]*axiom[[:space:]]' . --include='*.lean'; then
  echo "ERROR: forbidden proof escape or user axiom found." >&2
  exit 7
fi
echo "D5 OFFLINE LEAN VERIFICATION: PASS"
