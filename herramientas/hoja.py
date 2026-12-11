"""Junta los PNG de prueba (SOLO=...) de un video en una hoja de contacto y los borra.
Uso: python3 herramientas/hoja.py 49 hoja49.jpg   (para 1-9 usar 01..09)"""
import sys, glob, os
from PIL import Image
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
num, out = sys.argv[1].zfill(2), sys.argv[2]
d = os.path.join(REPO, "trabajo", "estilos_2d", "")
fs = sorted(glob.glob(d + f"test_{num}_*.png"), key=lambda f: float(f.rsplit("_", 1)[1][:-4]))
if not fs:
    sys.exit("no hay PNG de prueba para " + num)
tw, th = 288, 512
sh = Image.new("RGB", (tw * 5, th * ((len(fs) + 4) // 5)))
for i, f in enumerate(fs):
    sh.paste(Image.open(f).convert("RGB").resize((tw, th)), ((i % 5) * tw, (i // 5) * th))
sh.save(out, quality=85)
for f in fs:
    os.remove(f)
