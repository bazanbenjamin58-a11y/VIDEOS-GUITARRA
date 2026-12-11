#!/bin/bash
# Renderiza videos de la serie.  Uso:  herramientas/render.sh 49 50 51      (voz Charon)
#                                      herramientas/render.sh 31:Kore       (otra voz)
# Prueba rápida (PNG sueltos, sin video):  SOLO="0.5,5,10,15,20" herramientas/render.sh 49
#   y después:  python3 herramientas/hoja.py 49 hoja49.jpg
REPO="$(cd "$(dirname "$0")/.." && pwd)"
export VIDEOS_ANIMADOS="$REPO"
for job in "$@"; do
  n=${job%%:*}; voz=Charon; [[ "$job" == *:* ]] && voz=${job##*:}
  python3 "$REPO/herramientas/gemini_voz.py" "$REPO/proyectos/$n/video.py" "$voz" 2>&1 | grep -v "^   [0-9]" | tail -3
done
