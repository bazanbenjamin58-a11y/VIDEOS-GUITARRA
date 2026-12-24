"""109 Selah, la palabra misteriosa de los Salmos — Biblia, fórmula soniko."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from tema_biblia import *
TT = {}

CFG = dict(num=109, nombre="Selah, la palabra misteriosa", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="En los Salmos hay una palabra que nadie sabe bien qué significa: ¡Selah! Aparece setenta y una "
                 "veces. Muchos creen que era una indicación musical, como una pausa o un cambio. Por eso algunas "
                 "Biblias la dejan sin traducir. ¿Vos la habías visto?",
           sub=SUB)


def selah(tp, w, h, t, ki):
    tp.rect(30, 30, w - 30, h - 30, fill=(245, 232, 200), outline=TINTA, w=3, r=16)
    for i in range(3):
        y = 65 + i * 32
        tp.line([(60, y), (w - 60 - i * 60, y)], 5, (190, 165, 125))
    k = smooth(ramp(t, 0.3, 0.9))
    if k > 0:
        s = 30 + 30 * k + 4 * math.sin(t * 6)
        tp.text(w / 2, 195, "SELAH", "arialblack", s * 1.4, TERRA)
        tp.rect(w / 2 - 28, 255, w / 2 - 10, 300, fill=TINTA)
        tp.rect(w / 2 + 10, 255, w / 2 + 28, 300, fill=TINTA)
    tp.text(w / 2, h - 50, "71 VECES", "arialblack", 34, TINTA)


SPEC = dict(
    num=109, acabado=True, musica="lofi", tema=TEMA,
    gancho=[("UNA PALABRA DE", WHITE), ("LOS SALMOS QUE", DORADO), ("NADIE ENTIENDE", WHITE)],
    gancho_hasta="aparece",
    error="selah",
    sello=("¡SELAH!", TERRA),
    sello_sfx="chime",
    fondos=[(None, 94), ("aparece", 107), ("biblias", 81)],
    vivo=True, transicion="fundido", ambiente="luces",
    poses=[(None, "señala"), ("selah", "piensa"), ("aparece", "explica"), ("creen", "piensa"),
           ("biblias", "encoge"), ("habias", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(selah, "creen", x=705, w=480, h=400, y=1050),
        tarjeta("aparece", "biblias", "71 VECES", "EN LOS SALMOS", TERRA, s1=52, s2=44, w=560, h=180),
        tarjeta("creen", "habias", "¿UNA PAUSA", "MUSICAL?", TERRA, s1=50, s2=50, w=560, h=180),
        pregunta_card("habias", "¿Vos la", "habías visto?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
