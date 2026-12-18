"""84 El Mesías en 24 días — Navidad y Biblia, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=84, nombre="El Mesías en 24 días", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="El Mesías de Händel, el del Aleluya que suena cada Navidad, lo compuso en solo veinticuatro días. Toda la letra sale de la Biblia. Y lo más loco: no se estrenó en Navidad, sino en abril de mil setecientos cuarenta y dos, en Dublín. ¿Lo escuchaste entero?",
           sub=SUB)

def calendario(tp, w, h, t, ki):
    d = 1 + int(round(23 * smooth(ramp(t, 0.3, 2.8))))
    tp.rect(100, 66, w - 100, h - 84, fill=WHITE, outline=TINTA, w=6, r=14)
    tp.rect(100, 66, w - 100, 126, fill=TERRA, r=14)
    tp.rect(100, 100, w - 100, 126, fill=TERRA)
    tp.text(w / 2, 96, "DÍA", "arialblack", 34, WHITE)
    for x in (150, w - 150):
        tp.circle(x, 66, 11, fill=TINTA)
    tp.text(w / 2, h / 2 + 34, str(d), "arialblack", 128, TINTA)
    notas(tp, w - 110, 160, t, TERRA)
    if d >= 24:
        tp.text(w / 2, h - 36, "¡TERMINADO! · 1741", "arialblack", 34, VERDE_N)
    else:
        tp.text(w / 2, h - 36, "AGOSTO · 1741", "arialblack", 34, TERRA)


SPEC = dict(
    num=84, acabado=True, musica="pop", tema=TEMA,
    gancho=[("EL MESÍAS", WHITE), ("COMPUESTO", DORADO), ("¡EN 24 DÍAS!", WHITE)],
    gancho_hasta="letra",
    error="veinticuatro",
    sello=("¡24 DÍAS!", TERRA),
    sello_sfx="chime",
    fondos=[(None, 36), ("letra", 27), ("loco", 26)],
    poses=[(None, "señala_arriba"), ("veinticuatro", "susto"), ("letra", "explica"), ("loco", "brazos_arriba"),
           ("abril", "explica"), ("escuchaste", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(calendario, "letra", x=705, w=480, h=400, y=1050),
        tarjeta("letra", "loco", "LA LETRA", "SALE DE LA BIBLIA", TERRA, s1=52, s2=40, w=580, h=180),
        tarjeta("loco", "escuchaste", "ESTRENO: ABRIL 1742", "DUBLÍN, IRLANDA", TERRA, s1=40, s2=40, w=620, h=180),
        pregunta_card("escuchaste", "¿Lo escuchaste", "entero alguna vez?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
