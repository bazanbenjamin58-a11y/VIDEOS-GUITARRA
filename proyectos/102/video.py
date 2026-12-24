"""102 Nylon en una eléctrica no suena — guitarra, fórmula soniko."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
TT = {}
VERDE = (18, 60, 45)
LIMA = (170, 240, 60)
ROJO = (235, 50, 60)
COBRE = (200, 110, 50)
TINTA = (20, 40, 30)

CFG = dict(num=102, nombre="Nylon en una eléctrica", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Si le ponés cuerdas de nylon a tu eléctrica… ¡no suena! Las pastillas son imanes con alambre de "
                 "cobre enrollado. La cuerda de metal mueve el campo del imán y eso se vuelve señal. El nylon no es "
                 "metal: la pastilla ni se entera. ¿Vos lo probarías?",
           sub=dict(comun.SUB, hi=LIMA, stroke_col=VERDE, shadow=VERDE))


def pastilla(tp, w, h, t, ki):
    cx = w / 2
    # imán con bobina
    tp.rect(cx - 150, 230, cx + 150, 300, fill=(60, 60, 70), outline=TINTA, w=3, r=12)
    for i in range(10):
        tp.line([(cx - 140 + i * 31, 238), (cx - 125 + i * 31, 292)], 6, COBRE)
    tp.text(cx, 335, "IMÁN + COBRE", "arialblack", 30, TINTA)
    # cuerda de metal vibrando (arriba) y nylon tachado
    k = smooth(ramp(t, 0.8, 1.4))
    for j, (y, col, lab) in enumerate(((90, (170, 170, 180), "METAL"), (170, (240, 230, 200), "NYLON"))):
        pts = []
        amp = 10 if j == 0 else 10
        for i in range(21):
            x = 40 + i * (w - 80) / 20
            pts.append((x, y + amp * math.sin(t * 18 + i) * math.sin(math.pi * i / 20)))
        tp.line(pts, 6, col)
        tp.text(70, y - 30, lab, "arialblack", 24, TINTA)
    tp.line([(w - 95, 85), (w - 75, 105), (w - 40, 65)], 9, (40, 170, 70))
    if k > 0:
        tp.line([(w - 100, 140), (w - 40, 200)], 9, ROJO)
        tp.line([(w - 100, 200), (w - 40, 140)], 9, ROJO)


SPEC = dict(
    num=102, acabado=True, musica="rock",
    tema=dict(barra=VERDE, num=LIMA, num_txt=VERDE, gancho_borde=VERDE, card=WHITE, borde=VERDE, tinta=TINTA,
              estilo="blanca", acento=(50, 140, 40)),
    gancho=[("NYLON EN TU", WHITE), ("ELÉCTRICA", LIMA), ("¿QUÉ PASA?", WHITE)],
    gancho_hasta="pastillas",
    error="suena",
    sello=("¡NO SUENA!", ROJO),
    sello_sfx="boom",
    fondos=[(None, 86), ("pastillas", 111), (("nylon", 1), 99)],
    vivo=True, transicion="circulo", ambiente="notas",
    poses=[(None, "señala"), ("suena", "susto"), ("pastillas", "explica"), ("mueve", "explica"),
           (("nylon", 1), "encoge"), ("probarias", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(pastilla, "mueve", x=705, w=480, h=380, y=1050),
        tarjeta("mueve", ("nylon", 1), "EL METAL MUEVE", "EL CAMPO DEL IMÁN", (50, 140, 40), s1=46, s2=40, w=600, h=180),
        tarjeta(("nylon", 1), "probarias", "EL NYLON", "NI SE ENTERA", ROJO, s1=50, s2=46, w=560, h=180),
        pregunta_card("probarias", "¿Vos lo", "probarías?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
