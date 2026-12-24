"""Hoja para revisar un carrusel de un vistazo: python3 revisa.py CARPETA_DEL_CARRUSEL salida.png"""
import glob, sys
from PIL import Image
fs = sorted(glob.glob(sys.argv[1] + '/*.jpg')); w, h = 560, 700
im = Image.new('RGB', (5 * (w + 8), ((len(fs) + 4) // 5) * (h + 8)), 'white')
for i, f in enumerate(fs): im.paste(Image.open(f).resize((w, h), Image.LANCZOS), ((i % 5) * (w + 8), (i // 5) * (h + 8)))
im.save(sys.argv[2])
