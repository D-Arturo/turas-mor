# Deja en PY el primer Python 3 que funcione. Se usa con «source».
# En Windows, python3 puede ser solo el alias de Microsoft Store: se usa el primero que arranque de verdad.
PY=()
for candidate in "python3" "py -3" "python"; do
  read -ra cmd <<< "$candidate"
  if "${cmd[@]}" -c "import sys; sys.exit(sys.version_info[0] != 3)" >/dev/null 2>&1; then PY=("${cmd[@]}"); break; fi
done
if [ "${#PY[@]}" -eq 0 ]; then
  echo "Falta Python 3: no funciona python3, py -3 ni python" >&2
  exit 1
fi
