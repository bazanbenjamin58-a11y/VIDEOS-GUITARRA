"""290 Squier no nació haciendo guitarras."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=290, nombre='Squier no nació haciendo guitarras', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 66),
           texto='¡Squier no nació haciendo guitarras: hacía cuerdas! Victor Squier las fabricaba desde mil ochocientos noventa. Fender se las compraba, y un día compró la fábrica entera. En el ochenta y dos les puso ese nombre a sus guitarras más accesibles, ¡y medio mundo arrancó con una! ¿Vos tuviste una?')


def dibujo(tp, w, h, t, ki):
    u = P.paso(t, TT, "o")
    P.tit(tp, w, "1982: GUITARRAS" if u > 0.5 else "1890: CUERDAS", AC, m=38)
    q = t * 3
    cx, cy = 128, 214
    tp.circle(cx, cy, 78, fill=(196, 140, 84), outline=TINTA, w=5)
    for k in range(5):
        tp.circle(cx, cy, 68 - k * 8, outline=(206, 210, 220) if k % 2 else (150, 156, 170), w=6)
    tp.circle(cx, cy, 26, fill=(196, 140, 84), outline=TINTA, w=4)
    for j in range(3):
        a = q + j * 2 * math.pi / 3
        tp.line([(cx, cy), (cx + 22 * math.cos(a), cy + 22 * math.sin(a))], 6, TINTA)
    tp.circle(cx, cy, 8, fill=TINTA)
    tp.poly([(86, 344), (108, 262), (148, 262), (170, 344)], fill=(120, 80, 48), outline=TINTA, w=5)
    tp.circle(cx, cy, 8, fill=TINTA)
    guitar(tp, 352 - 8 * u, 266 - 9 * u * abs(math.sin(t * 5)), 0.36 + 0.05 * u, 12, "crema")
    pts = [(cx + 10, cy - 70)]
    for i in range(1, 17):
        k = i / 16
        pts.append((138 + 236 * k, 144 + 24 * k - 34 * math.sin(math.pi * k) + 5 * math.sin(k * 14 - t * 8)))
    tp.line(pts, 4, (120, 126, 142))
    P.notas(tp, t, 196, 270, 330, 200, 3, AC, 0.7)


SPEC = P.spec(
    290, "rojo", "rock", ['SQUIER NO NACIÓ', 'HACIENDO', 'GUITARRAS'], 'Victor', 'cuerdas', '¡CUERDAS!',
    fondos=[(None, 96), ('Victor', 158), ('ochenta', 120)],
    poses=[(None, 'señala'), ('cuerdas', 'susto'), ('Victor', 'explica'), ('Fender', 'explica'), ('ochenta', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Victor', 'Fender', '1890: CUERDAS', 'DE VIOLÍN Y BANJO'), ('Fender', 'ochenta', 'FENDER COMPRÓ', 'TODA LA FÁBRICA'), ('ochenta', 'Vos', '1982: LLEGAN', 'LAS GUITARRAS')],
    preg=('Vos', '¿Vos tuviste', 'una?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'o': 'ochenta y dos'})
