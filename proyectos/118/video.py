"""118 Cómo agarrar la púa — práctica de guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=118, nombre="Cómo agarrar la púa", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 74),
           texto='Si la púa se te traba en las cuerdas… ¡estás mostrando demasiada punta! Apoyala sobre el costado del índice y tapala con el pulgar. Que asomen solo unos milímetros. Agarrala firme, pero sin hacer fuerza. ¿Vos cuánta punta dejás?')


def dibujo(tp, w, h, t, ki):
    k = smooth(ramp(t, TT["a"] - 0.3, 0.7))
    dy = lerp(48, 0, k) + 4 * math.sin(t * 7)
    cx = w / 2 - 30
    y = 95 + dy
    tp.poly([(cx - 85, y), (cx - 60, y - 22), (cx + 60, y - 22), (cx + 85, y), (cx + 50, y + 90), (cx + 9, y + 158), (cx - 9, y + 158), (cx - 50, y + 90)], fill=AC, outline=TINTA, w=5)
    piel = (225, 170, 130)
    tp.rect(cx - 230, 58, cx + 62, 208, fill=piel, outline=TINTA, w=5, r=70)
    tp.rect(cx - 20, 88, cx + 50, 160, fill=(250, 215, 190), outline=TINTA, w=3, r=30)
    tp.line([(20, 290), (w - 20, 290)], 7, (150, 130, 110))
    l, c = ("DEMASIADA PUNTA", ROJO) if k < 0.5 else ("¡JUSTA!", VERDE)
    tp.text(w / 2, 340, l, "arialblack", 40, c)
    if k < 0.5:
        tp.line([(cx + 105, 215), (cx + 105, 298)], 6, ROJO)
    else:
        tp.line([(cx + 105, 214), (cx + 105, 252)], 6, VERDE)


SPEC = P.spec(
    118, "rojo", "rock", ['SE TE TRABA LA PÚA', 'MOSTRÁS MUCHA', 'PUNTA'], 'costado', 'demasiada', '¡MUCHA!',
    fondos=[(None, 99), ('asomen', 120)],
    poses=[(None, 'encoge'), ('demasiada', 'susto'), ('costado', 'explica'), ('asomen', 'explica'), ('firme', 'festeja'), ('dejas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('costado', 'asomen', 'SOBRE EL ÍNDICE', 'TAPADA CON EL PULGAR'), ('asomen', 'firme', 'QUE ASOMEN', 'UNOS MILÍMETROS'), ('firme', 'dejas', 'FIRME', 'PERO SIN FUERZA')],
    preg=('dejas', '¿Cuánta punta', 'dejás vos?'),
    lado='izq', transicion='persiana', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'asomen'})
