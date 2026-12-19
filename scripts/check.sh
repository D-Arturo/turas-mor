#!/usr/bin/env bash
# Comprobación completa del proyecto. La usan la pipeline y el hook Stop de Claude.
# Funciona desde un clon limpio con Python 3 y pytest (node es opcional: si está, se revisa el JavaScript).
# Sale con 0 si todo pasa y con 1 si algo falla.
set -uo pipefail
cd "$(dirname "$0")/.."

if ! python3 -c "import pytest" 2>/dev/null; then
  echo "Falta pytest: python3 -m pip install pytest" >&2
  exit 1
fi

python3 build.py >/dev/null || { echo "build.py ha fallado" >&2; exit 1; }
python3 -m pytest -q --tb=short -rf
