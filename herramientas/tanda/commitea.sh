# guarda y sube solo lo terminado: nada de MP4 a medio hacer ni fondos de prueba en chico
cd /home/user/videos-guitarra
git add skill herramientas proyectos trabajo/estilos_2d/gemini_*.pcm *.md cola_publicacion.json listos/*.txt 2>/dev/null
for f in $(git ls-files -o -m --exclude-standard fondos); do python3 -c "
import sys; from PIL import Image
sys.exit(0 if Image.open(sys.argv[1]).size==(1080,1920) else 1)" "$f" 2>/dev/null && git add "$f"; done
git diff --cached --quiet && { echo "nada para guardar"; exit; }
git commit -q -m "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_011irzyc1qxRW5GYt5rwz7Ve" && git pull -q --rebase --autostash origin main && git push -q origin main 2>&1 | grep -v moved | tail -2; git log --oneline -1; git status --short | head -12
