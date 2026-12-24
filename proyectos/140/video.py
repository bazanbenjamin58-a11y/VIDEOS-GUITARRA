"""140 Hacé llorar a tu guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=140, nombre='Hacé llorar a tu guitarra', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 62),
           texto='Tu guitarra puede llorar… ¡estirando una cuerda! Eso es un bend. Empujala en el traste siete hasta que suene como el nueve. El secreto: empujá con tres dedos juntos, no con uno solo. Y antes tocá el nueve, así tenés la nota en el oído. ¿Te quedan afinados?')


def dibujo(tp, w, h, t, ki):
    k = P.ida_vuelta(t, 0.7, 0.6)
    tp.text(w / 2, 46, "¡BEND!", "arialblack", 46, AC)
    x0, x1, y0 = 40, w - 30, 110
    tp.rect(x0, y0 - 16, x1, y0 + 196, fill=(105, 65, 40), r=6)
    dx = (x1 - x0) / 4
    for i in range(5):
        tp.line([(x0 + i * dx, y0 - 16), (x0 + i * dx, y0 + 196)], 5, (225, 225, 230))
    for i in range(4):
        tp.text(x0 + (i + 0.5) * dx, y0 + 210, str(6 + i), "arialblack", 26, AC if i in (1, 3) else TINTA)
    px = x0 + 1.5 * dx
    for s in range(6):
        y = y0 + s * 36
        col, g = (235, 215, 170), 2 + s * 0.7
        if s == 2:
            continue
        tp.line([(x0, y), (x1, y)], g, col)
    y = y0 + 72
    yb = y - 50 * k
    tp.line([(x0, y), (px, yb), (x1, y)], 6, (255, 230, 120))
    for j in (2, 1, 0):
        tp.circle(px - j * 30, yb + j * 12 * k, 18, fill=(225, 45, 55), outline=WHITE, w=3)
    tp.text(w / 2, 352, "SUENA COMO EL " + ("9" if k > 0.85 else "7" if k < 0.15 else "8"), "arialblack", 28, TINTA)


SPEC = P.spec(
    140, "violeta", "blues", ['TU GUITARRA', 'PUEDE LLORAR', 'ASÍ'], 'bend', 'estirando', '¡ESTIRALA!',
    fondos=[(None, 83), ('bend', 102), ('secreto', 91)],
    poses=[(None, 'señala'), ('estirando', 'festeja'), ('Empujala', 'explica'), ('secreto', 'explica'), ('antes', 'festeja'), ('afinados', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Empujala', 'secreto', 'EMPUJÁ EN EL 7', 'QUE SUENE COMO EL 9'), ('secreto', 'antes', 'TRES DEDOS JUNTOS', 'NO UNO SOLO'), ('antes', 'afinados', 'PRIMERO TOCÁ EL 9', 'Y ESCUCHALO')],
    preg=('afinados', '¿Te quedan', 'afinados?'),
    lado='der', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
