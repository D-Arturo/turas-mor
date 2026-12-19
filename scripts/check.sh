#!/usr/bin/env bash
# Comprobación completa del proyecto. La usan la pipeline y el hook Stop de Claude.
# Funciona desde un clon limpio con Python 3 y tests/requirements.txt. Sin node o sin playwright se saltan sus tests y se avisa;
# en la pipeline están los dos.
# Sale con 0 si todo pasa y con 1 si algo falla.
set -uo pipefail
cd "$(dirname "$0")/.."

source scripts/find-python.sh

if ! "${PY[@]}" -c "import pytest, pytest_bdd" 2>/dev/null; then
  echo "Faltan pytest o pytest-bdd: ${PY[*]} -m pip install -r tests/requirements.txt" >&2
  exit 1
fi

# No se ejecuta build.py aquí: regeneraría index.html y taparía que la página guardada no está al día.
"${PY[@]}" -m pytest -q --tb=short -rfs
