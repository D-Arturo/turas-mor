#!/usr/bin/env bash
# Mutation testing con mutmut: cambia build.py de muchas formas y lista los cambios que ningún test detecta.
#   bash scripts/mutation.sh                 ejecuta todo y muestra los supervivientes
#   bash scripts/mutation.sh browse          los recorre en la terminal
#   bash scripts/mutation.sh show <mutante>  enseña el cambio
# Que sobrevivan mutantes no es un fallo; sale con error solo si mutmut no puede ejecutarse.
set -euo pipefail
cd "$(dirname "$0")/.."
source scripts/find-python.sh
export PYTHONUTF8=1

# «python -m mutmut» falla en Windows, donde además el comando mutmut puede no estar en el PATH.
mutmut() { "${PY[@]}" -c "from mutmut.__main__ import cli; cli(prog_name='mutmut')" "$@"; }

"${PY[@]}" -c "import mutmut" 2>/dev/null || { echo "Falta mutmut: ${PY[*]} -m pip install mutmut" >&2; exit 1; }
if [ "$#" -gt 0 ]; then mutmut "$@"; exit; fi

rm -rf mutants  # empezar de cero: los resultados guardados no tienen en cuenta los cambios en los tests
mutmut run
mutmut export-cicd-stats >/dev/null
echo
echo "Sobreviven:"
mutmut results | grep -E ": (survived|no tests|suspicious)" || echo "ninguno"
