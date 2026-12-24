"""94 Las cuerdas de tripa — fórmula soniko."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE, YEL, NAVY, PINK
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
TT = {}
BORDO = (90, 25, 40)
ROSA = (255, 140, 160)
ROSA_T = (205, 50, 92)   # para textos sobre la tarjeta clara
TINTA = (60, 20, 30)

CFG = dict(num=94, nombre="Las cuerdas eran de tripa", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Las cuerdas de tu criolla antes eran… ¡de tripa de oveja! Se cortaban y se desafinaban con la "
                 "humedad. Después de la Segunda Guerra, Albert Augustine hizo las primeras de nylon, con ayuda de "
                 "Andrés Segovia. ¿Te imaginás tocar con tripa?",
           sub=dict(comun.SUB, hi=ROSA, stroke_col=BORDO, shadow=BORDO))


def cuerdas(tp, w, h, t, ki):
    k = smooth(ramp(t, 0.3, 1.4))
    for i in range(6):
        y = 90 + i * 40
        col = (200, 160, 100) if k < 0.5 else (130, 130, 160)
        pts = [(40 + j * 20, y + (6 * math.sin(j * 0.9 + t * 9) if i < 3 else 0)) for j in range(21)]
        tp.line(pts, 3 + i * 1.2, col)
    tp.text(w / 2, 40, "TRIPA" if k < 0.5 else "NYLON", "arialblack", 54, ROSA_T)
    tp.text(w / 2, h - 50, "1940s" if k >= 0.5 else "ANTES", "arialblack", 40, BORDO)


SPEC = dict(
    num=94, acabado=True, musica="blues",
    tema=dict(barra=BORDO, num=ROSA, num_txt=BORDO, gancho_borde=BORDO, card=(250, 238, 240), borde=BORDO, tinta=TINTA,
              estilo="blanca", acento=ROSA_T),
    gancho=[("TUS CUERDAS", WHITE), ("ANTES ERAN", ROSA), ("¡DE TRIPA!", WHITE)],
    gancho_hasta="cortaban",
    error="oveja",
    sello=("¡DE OVEJA!", ROSA_T),
    sello_sfx="boom",
    fondos=[(None, 110), ("cortaban", 80), ("Despues", 156)],
    vivo=True, transicion="fundido", ambiente="hojas",
    poses=[(None, "señala"), ("oveja", "susto"), ("cortaban", "encoge"), ("Despues", "explica"), ("imaginas", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(cuerdas, "Despues", x=705, w=480, h=400, y=1050),
        tarjeta("cortaban", "Despues", "SE CORTABAN", "Y SE DESAFINABAN", ROSA_T, s1=50, s2=40, w=580, h=180),
        tarjeta("Despues", "imaginas", "ALBERT AUGUSTINE", "LAS PRIMERAS DE NYLON", ROSA_T, s1=44, s2=36, w=620, h=180),
        pregunta_card("imaginas", "¿Te imaginás", "tocar con tripa?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
