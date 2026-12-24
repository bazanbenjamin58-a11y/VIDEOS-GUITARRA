"""117 El ritmo que sirve para todo — práctica de guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=117, nombre="El ritmo que sirve para todo", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 64),
           texto='Un solo ritmo te sirve para… ¡muchísimas canciones! Es abajo, abajo, arriba, arriba, abajo, arriba. El secreto: la mano nunca frena, aunque a veces no toque las cuerdas. Empezá lento y repetilo. ¿Con qué canción lo probarías?')


def dibujo(tp, w, h, t, ki):
    pat = (("v", 1), ("^", 0), ("v", 1), ("^", 1), ("v", 0), ("^", 1), ("v", 1), ("^", 1))
    paso = int(t * 4) % 8
    tp.text(w / 2, 48, "EL RASGUEO", "arialblack", 44, AC)
    for i, (d, si) in enumerate(pat):
        x = 50 + i * (w - 100) / 7
        on = paso == i
        c = ((255, 230, 120) if on else AC) if si else (85, 115, 100)
        g = 14 if si else 7
        L = 62 if on and si else 50
        y0, y1 = (185 - L, 185 + L) if d == "v" else (185 + L, 185 - L)
        s = 1 if d == "v" else -1
        tp.line([(x, y0), (x, y1 - 14 * s)], g, c)
        tp.poly([(x - 21, y1 - 24 * s), (x + 21, y1 - 24 * s), (x, y1 + 6 * s)], fill=c)
        tp.text(x, 285, str(i // 2 + 1) if i % 2 == 0 else "y", "arialblack", 32, TINTA if on else (165, 180, 170))
    tp.text(w / 2, 342, "GRIS: PASA SIN TOCAR", "arialblack", 26, TINTA)


SPEC = P.spec(
    117, "pizarra", "folk", ['UN SOLO RITMO', 'PARA MUCHÍSIMAS', 'CANCIONES'], ('abajo', 0), 'muchisimas', '¡UNO SOLO!',
    fondos=[(None, 121), ('secreto', 85)],
    poses=[(None, 'señala'), ('muchisimas', 'festeja'), (('abajo', 0), 'explica'), ('secreto', 'explica'), ('Empeza', 'festeja'), ('probarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[(('abajo', 0), 'secreto', 'ABAJO, ABAJO, ARRIBA', 'ARRIBA, ABAJO, ARRIBA'), ('secreto', 'Empeza', 'EL SECRETO:', 'LA MANO NUNCA FRENA'), ('Empeza', 'probarias', 'EMPEZÁ LENTO', 'Y REPETILO')],
    preg=('probarias', '¿Con qué canción', 'lo probarías?'),
    lado='der', transicion='barrido', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
