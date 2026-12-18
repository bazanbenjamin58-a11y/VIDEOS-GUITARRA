"""93 El sonido no sale del agujero — fórmula soniko."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE, YEL, NAVY, PINK
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
TT = {}
MARRON = (70, 40, 22)
NARANJA = (255, 150, 50)
TINTA = (60, 35, 20)

CFG = dict(num=93, nombre="El sonido no sale del agujero", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="¿Creés que el sonido de tu guitarra sale por el agujero? ¡No! El que suena es la tapa: la madera "
                 "vibra como un parlante. El agujero ayuda a que el aire de adentro resuene y refuerce los graves. "
                 "¿Vos lo sabías?",
           sub=dict(comun.SUB, hi=NARANJA, stroke_col=MARRON, shadow=MARRON))


def tapa(tp, w, h, t, ki):
    guitar(tp, w / 2 - 20, h / 2 + 70, 0.62, -90, "acustica")
    k = smooth(ramp(t, 0.2, 1.0))
    for j in range(4):
        r = 60 + ((t * 120 + j * 45) % 180)
        tp.arc(w / 2 + 40, h / 2 + 70, r, -60, 60, 5, NARANJA)
    tp.text(w / 2, 46, "VIBRA LA TAPA", "arialblack", 44, NARANJA)


SPEC = dict(
    num=93, acabado=True, musica="pop",
    tema=dict(barra=MARRON, num=NARANJA, num_txt=MARRON, gancho_borde=MARRON, card=(250, 240, 225), borde=MARRON,
              tinta=TINTA, estilo="cuaderno", acento=NARANJA),
    gancho=[("EL SONIDO", WHITE), ("NO SALE", NARANJA), ("DEL AGUJERO", WHITE)],
    gancho_hasta="madera",
    error="tapa",
    sello=("¡LA TAPA!", NARANJA),
    sello_sfx="boom",
    fondos=[(None, 29), ("madera", 11), ("ayuda", 17)],
    poses=[(None, "señala"), ("tapa", "susto"), ("madera", "explica"), ("ayuda", "explica"), ("sabias", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(tapa, "ayuda", x=705, w=480, h=420, y=1040),
        tarjeta("madera", "ayuda", "SUENA LA TAPA", "VIBRA COMO UN PARLANTE", NARANJA, s1=48, s2=34, w=620, h=180),
        tarjeta("ayuda", "sabias", "EL AGUJERO", "REFUERZA LOS GRAVES", NARANJA, s1=50, s2=38, w=600, h=180),
        pregunta_card("sabias", "¿Vos lo", "sabías?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
