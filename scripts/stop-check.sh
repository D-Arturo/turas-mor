#!/usr/bin/env bash
# Hook Stop de Claude: antes de dar por terminada una tarea, ejecuta scripts/check.sh.
# Salidas: 0 = puede terminar; 2 = la comprobación falla y Claude debe arreglarla (lee stderr).
# Tras 3 intentos fallidos seguidos deja terminar, para que un fallo imposible no bloquee la sesión.
cd "$(dirname "$0")/.."
COUNTER=".claude/.stop-attempts"

if out=$(bash scripts/check.sh 2>&1); then
  rm -f "$COUNTER"
  exit 0
fi

n=$(( $(cat "$COUNTER" 2>/dev/null || echo 0) + 1 ))
if [ "$n" -ge 3 ]; then
  rm -f "$COUNTER"
  echo "scripts/check.sh sigue fallando tras 3 intentos. Explica al usuario qué falla y no subas a main." >&2
  exit 0
fi
echo "$n" > "$COUNTER"
{
  echo "scripts/check.sh falla (intento $n de 3). Arréglalo antes de terminar:"
  echo "$out" | grep -E "^(FAILED|ERROR)|^E |Falta|ha fallado" | head -40
} >&2
exit 2
