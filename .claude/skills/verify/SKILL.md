---
name: verify
description: Comprueba que la página del viaje funciona de verdad desde un clon limpio, con tests y capturas en ordenador y móvil. Úsala antes de dar por terminado cualquier cambio.
---

# Verificar la página Turas mòr

1. Instalar lo necesario (una vez por máquina):
   ```bash
   python3 -m pip install -r tests/requirements.txt
   python3 -m playwright install chromium
   ```
2. Comprobación completa (la misma que ejecuta la pipeline):
   ```bash
   bash scripts/check.sh
   ```
3. Si el cambio toca algo visible, sacar capturas y mirarlas:
   ```bash
   python3 scripts/screenshots.py            # con Internet: mapa real de OpenFreeMap
   python3 scripts/screenshots.py --sin-red  # sin Internet: el mapa sale vacío, el resto de la página se ve igual
   ```
   Las imágenes quedan en `screenshots/` (ordenador a 1440 px y móvil a 390 px, una por pestaña). Revisa al menos la pestaña que hayas cambiado en las dos medidas: textos cortados, elementos que se solapan, la leyenda tapando el mapa en el móvil, colores de los días.
4. Después del push, comprobar que la pipeline queda en verde:
   ```bash
   gh run list -w Pipeline -L 1
   ```
   Si falla, abre el aviso «Pipeline roto en main»; el resumen de la ejecución dice qué test falla.
