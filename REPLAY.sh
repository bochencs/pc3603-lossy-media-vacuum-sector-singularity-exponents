#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
if command -v shasum >/dev/null; then shasum -a 256 -c SHA256SUMS; else sha256sum -c SHA256SUMS; fi
python3 -B -W error check.py
python3 -B -W error dyadic.py
python3 -B -W error audit_particles.py
here="$(pwd)"
(cd "$MATHLIB_ROOT" && lake env lean "$here/Sectors.lean")
python3 -B -W error typeset.py
echo "REPLAY FINISHED"
