"""145 Entró al fuego por su guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=145, nombre='Entró al fuego por su guitarra', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 60),
           texto='B.B. King entró a un incendio… ¡para salvar su guitarra! En un baile, dos hombres se pelearon, volcaron un tacho con querosén y el salón se prendió fuego. Peleaban por una mujer: Lucille. Desde entonces, todas sus guitarras se llaman así. ¿La tuya tiene nombre?')


def dibujo(tp, w, h, t, ki):
    tp.text(w / 2, 46, "¡LUCILLE!", "arialblack", 48, AC)
    for x, e in ((70, 0.8), (150, 1.0), (240, 0.85), (330, 1.05), (415, 0.8)):
        f = e * (1 + 0.12 * math.sin(t * 11 + x))
        for z, c in ((1, (240, 92, 30)), (.65, (255, 165, 40)), (.35, (255, 236, 130))):
            tp.poly([(x + a * z, 350 - b * z * f) for a, b in ((-52, 0), (-42, 80), (-20, 55), (-6, 185), (18, 100), (34, 130), (44, 50), (52, 0))], fill=c)
    guitar(tp, 125, 215 + 6 * math.sin(t * 5), 0.62, 80 + 3 * math.sin(t * 5), "electrica")


SPEC = P.spec(
    145, "violeta", "blues", ['ENTRÓ AL FUEGO', 'PARA SALVAR', 'SU GUITARRA'], 'baile', 'salvar', '¡AL FUEGO!',
    fondos=[(None, 161), ('baile', 93), ('Desde', 91)],
    poses=[(None, 'señala'), ('salvar', 'susto'), ('baile', 'explica'), ('Peleaban', 'explica'), ('Desde', 'festeja'), ('tuya', 'señala')],
    dibujo=dibujo,
    tarjetas=[('baile', 'Peleaban', 'UNA PELEA VOLCÓ', 'UN TACHO CON FUEGO'), ('Peleaban', 'Desde', 'PELEABAN POR', 'LUCILLE'), ('Desde', 'tuya', 'TODAS SUS GUITARRAS', 'SE LLAMAN LUCILLE')],
    preg=('tuya', '¿La tuya', 'tiene nombre?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
