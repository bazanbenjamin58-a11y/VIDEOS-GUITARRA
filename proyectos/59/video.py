"""59 Brian May toca con una moneda — fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE, YEL, NAVY, PINK
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
TT = {}
TINTA = (30, 40, 80)
PLATA = (200, 205, 215)
AZUL = (60, 110, 230)

CFG = dict(num=59, nombre="Toca con una moneda", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Brian May, el guitarrista de Queen, no usa púa: ¡toca con una moneda! Una moneda inglesa vieja, de "
                 "seis peniques. Según él, el borde dentado le da a las notas un raspado especial. ¿Vos probaste "
                 "tocar con una moneda?",
           sub=dict(comun.SUB, hi=(255, 196, 60), stroke_col=TINTA, shadow=TINTA))


def moneda(tp, w, h, t, ki):
    tp.text(w / 2, 50, "SU PÚA", "arialblack", 48, AZUL)
    cx, cy, r = w / 2, h / 2 + 30, 135
    sx = abs(math.cos(t * 2.2)) * 0.85 + 0.15
    n = 40
    pts = []
    for j in range(n * 2):
        a = j * math.pi / n
        rr = r + (8 if j % 2 else 0)
        pts.append((cx + rr * math.cos(a) * sx, cy + rr * math.sin(a)))
    tp.poly(pts, fill=(150, 155, 165))
    tp.ellipse(cx - r * sx, cy - r, cx + r * sx, cy + r, fill=PLATA, outline=(120, 125, 135), w=5)
    if sx > 0.45:
        tp.text(cx, cy, "6d", "arialblack", 90 * sx, (110, 115, 125))


SPEC = dict(
    num=59, acabado=True, musica="pop",
    gancho=[("NO USA PÚA", WHITE), ("¡USA UNA MONEDA!", (255, 196, 60))],
    gancho_hasta="moneda",
    error=None,
    fondos=[(None, 33), ("inglesa", 18), ("borde", 9)],
    poses=[(None, "susto"), ("Queen", "explica"), ("moneda", "señala_arriba"), ("inglesa", "explica"),
           ("borde", "piensa"), ("probaste", "señala")],
    toca=[("borde", "probaste", "crema")],
    caras=[("borde", None, "feliz")],
    cards=[
        heroe(moneda, "inglesa", x=705, w=480, h=420),
        tarjeta("inglesa", "borde", "6 PENIQUES", "MONEDA INGLESA VIEJA", AZUL, s1=48, s2=34, w=620, h=180),
        tarjeta("borde", "probaste", "BORDE DENTADO", "= RASPADO ESPECIAL", PINK, s1=44, s2=36, w=620, h=180),
        pregunta_card("probaste", "¿Probaste tocar", "con una moneda?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt=dict())
