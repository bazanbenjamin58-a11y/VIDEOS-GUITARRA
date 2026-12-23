"""168 El bajo que no es un bajo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=168, nombre='El bajo que no es un bajo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 60),
           texto='Este bajo lo cantó todo el mundo… ¡y no es un bajo! Es una guitarra. En Seven Nation Army, Jack White la pasó por un pedal que la baja una octava entera. Los White Stripes eran solo dos: guitarra y batería. ¿Vos también creías que era un bajo?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "UNA OCTAVA ABAJO", AC)
    guitar(tp, 84, 200, 0.31, 50, "electrica")
    P.onda(tp, 215, 445, 130, 26, t, (225, 60, 60), 6, 0.13)
    tp.text(330, 182, "ENTRA", "arialblack", 24, TINTA)
    P.onda(tp, 215, 445, 290, 36, t, (120, 40, 60), 9, 0.05)
    tp.text(330, 350, "SALE", "arialblack", 24, TINTA)
    k = P.ida_vuelta(t, 0.4, 0.3)
    tp.rect(45, 262, 175, 345, fill=(200, 40, 50), outline=TINTA, w=5, r=10)
    tp.poly([(58, 275 + 10 * k), (162, 275 + 10 * k), (162, 312), (58, 312)], fill=(60, 30, 36))
    tp.circle(110, 329, 8, fill=(255, 220, 90) if k > 0.5 else (110, 40, 40))


SPEC = P.spec(
    168, "rojo", "rock", ['ESTE BAJO FAMOSO', 'NO ES', 'UN BAJO'], 'Seven', 'bajo', '¡ES GUITARRA!',
    fondos=[(None, 103), ('Seven', 86), ('Stripes', 96)],
    poses=[(None, 'señala'), ('guitarra', 'susto'), ('Seven', 'explica'), ('pedal', 'festeja'), ('Stripes', 'explica'), ('creias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Seven', 'pedal', 'JACK WHITE', 'CON UNA GUITARRA'), ('pedal', 'Stripes', 'UN PEDAL LA BAJA', 'UNA OCTAVA'), ('Stripes', 'creias', 'ERAN SOLO DOS:', 'GUITARRA Y BATERÍA')],
    preg=('creias', '¿Vos creías que', 'era un bajo?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
