"""Personaje de los videos recortado, con fondo transparente, para láminas e historias.
python3 herramientas/carruseles/personaje_png.py CARPETA"""
import os, sys
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
for d in ('proyectos', 'skill/videos-animados/motores/estilos_2d', 'skill/videos-animados/motores'): sys.path.insert(0, os.path.join(RAIZ, d))
from PIL import Image
from palitos import GESTOS, Pen, blend
from personajes import personaje
from comun import volumen

POSES = {'saluda': dict(g='saluda', e='feliz', b=.35), 'toca': dict(g='carga', e='feliz', b=.0, h='criolla'),
         'electrica': dict(g='carga', e='feliz', b=.3, h='electrica'), 'explica': dict(g='explica', b=.35),
         'festeja': dict(g='festeja', e='feliz', b=.5), 'piensa': dict(g='piensa', b=.0), 'senala': dict(g='señala', b=.3), 'arriba': dict(g='señala_arriba', e='feliz', b=.4)}


def haz(salida):
    os.makedirs(salida, exist_ok=True)
    for nombre, p in POSES.items():
        if p['g'] not in GESTOS: print('falta', p['g'], sorted(GESTOS)); continue
        im = Image.new('RGBA', (2400, 2900), (0, 0, 0, 0))
        personaje(Pen(im, ss=1), 'vos', 1200, 1500, 2100, GESTOS[p['g']], 1, p.get('b', 0), 0, p.get('e', 'neutral'), holding=p.get('h'))
        im = volumen(im); im = im.crop(im.getbbox())
        im.resize((im.width // 2, im.height // 2), Image.LANCZOS).save(os.path.join(salida, nombre + '.png')); print(nombre, im.size)


if __name__ == '__main__': haz(sys.argv[1])
