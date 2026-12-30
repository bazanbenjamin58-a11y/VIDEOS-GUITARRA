"""Arma el sitio para probarlo: python3 arma.py CARPETA_DE_CUADROS SITIO"""
import sys, os, glob
from PIL import Image
f, s = sys.argv[1:]; aq = os.path.dirname(os.path.abspath(__file__)) + '/pagina/'
for r in 'hv':
    os.makedirs(f'{s}/f/{r}', exist_ok=True)
    for p in glob.glob(f'{f}/f/{r}_*.png'):
        q = f'{s}/f/{r}/{p[-7:-4]}.webp'
        if not os.path.exists(q) or os.path.getmtime(q) < os.path.getmtime(p):
            try: Image.open(p).convert('RGB').save(q, quality=68 if r == 'h' else 64, method=5)
            except OSError: pass
if os.path.exists(f + '/placa.png'): Image.open(f + '/placa.png').convert('RGB').save(s + '/f/placa.webp', quality=86)
L = lambda n: open(aq + n).read()
open(s + '/epica.js', 'w').write(L('epica.js'))
open(s + '/index.html', 'w').write('<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Instrument+Sans:wght@400;500;600&display=swap"><style>body{margin:0;background:#050302}' + L('estilo.css') + '</style><div class="mg">' + L('cuerpo.html') + '</div><script type="module">import a from "/epica.js";a(document.querySelector(".mg"))</script></html>')
