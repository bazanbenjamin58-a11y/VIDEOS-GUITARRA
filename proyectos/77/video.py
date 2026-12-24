"""77 La banda de 4000 músicos — Historias de la Biblia, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=77, nombre="La banda de 4000 músicos", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="El rey David armó una banda de… ¡cuatro mil músicos! Según Primera de Crónicas veintitrés, cuatro mil levitas alababan con los instrumentos que él había hecho. Y doscientos ochenta y ocho eran cantores expertos. ¿Te sumarías a esa banda?",
           sub=SUB)

def multitud(tp, w, h, t, ki):
    n = int(4000 * smooth(ramp(t, 0.0, 0.8)))
    tp.text(w / 2, 52, f"{n:,}".replace(",", "."), "arialblack", 64, TERRA)
    for f in range(4):
        for c in range(9):
            x = 40 + c * 50 + (f % 2) * 25
            y = 126 + f * 54 + 4 * math.sin(t * 8 + c + f)
            if (f * 9 + c) / 36 <= n / 4000:
                tp.circle(x, y, 13, fill=(235, 190, 150), outline=TINTA, w=3)
                tp.rect(x - 14, y + 12, x + 14, y + 34, fill=(240, 235, 220) if (c + f) % 3 else DORADO, r=5)
    tp.text(w / 2, h - 30, "MÚSICOS", "arialblack", 36, TINTA)


SPEC = dict(
    num=77, acabado=True, musica="pop", tema=TEMA,
    gancho=[("UNA BANDA", WHITE), ("DE 4.000", DORADO), ("MÚSICOS", WHITE)],
    gancho_hasta="Segun",
    error="musicos",
    sello=("¡4.000!", TERRA),
    sello_sfx="boom",
    fondos=[(None, 95), ("Segun", 164), ("doscientos", 153)],
    vivo=True, transicion="barrido", ambiente="notas",
    poses=[(None, "brazos_arriba"), ("Segun", "explica"), ("instrumentos", "señala_arriba"), ("doscientos", "explica"),
           ("sumarias", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(multitud, "Segun", x=705, w=480, h=400, y=1050),
        tarjeta("Segun", "doscientos", "1 CRÓNICAS 23:5", "4.000 CON INSTRUMENTOS", TERRA, s1=46, s2=34, w=620, h=180),
        tarjeta("doscientos", "sumarias", "288 CANTORES", "EXPERTOS (1 CRÓN. 25:7)", TERRA, s1=48, s2=32, w=600, h=180),
        pregunta_card("sumarias", "¿Te sumarías", "a esa banda?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
