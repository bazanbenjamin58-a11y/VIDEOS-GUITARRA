"""79 Jesús cantó antes de la cruz — Historias de la Biblia, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=79, nombre="Jesús cantó antes de la cruz", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="¿Sabías que Jesús cantó la noche antes de la cruz? Después de la última cena, cuenta Mateo, cantaron un himno y recién ahí salieron al monte de los Olivos. En la cena de Pascua, los judíos cantaban salmos. ¿Conocías este detalle?",
           sub=SUB)

def cena(tp, w, h, t, ki):
    tp.rect(30, h / 2 + 40, w - 30, h / 2 + 80, fill=MADERA, outline=TINTA, w=5, r=8)
    tp.ellipse(80, h / 2 - 10, 200, h / 2 + 45, fill=(220, 170, 100), outline=TINTA, w=5)
    cx = w / 2 + 70
    tp.poly([(cx - 40, h / 2 - 70), (cx + 40, h / 2 - 70), (cx + 18, h / 2), (cx - 18, h / 2)], fill=DORADO, outline=TINTA, w=5)
    tp.rect(cx - 6, h / 2, cx + 6, h / 2 + 30, fill=DORADO)
    tp.rect(cx - 30, h / 2 + 28, cx + 30, h / 2 + 40, fill=DORADO, outline=TINTA, w=3)
    for j in range(3):
        x = w - 90
        fl = 8 * math.sin(t * 9 + j)
        tp.rect(x - 8 + j * 30, h / 2 - 20, x + 8 + j * 30, h / 2 + 40, fill=(245, 240, 220))
        tp.ellipse(x - 8 + j * 30, h / 2 - 50 + fl * 0.3, x + 8 + j * 30, h / 2 - 22, fill=(255, 200, 80))
    notas(tp, w / 2 - 60, 140, t, TERRA, n=4)
    tp.text(w / 2, 44, "LA ÚLTIMA CENA", "arialblack", 40, TERRA)
    tp.text(w / 2, h - 36, "MATEO 26:30", "arialblack", 36, TINTA)


SPEC = dict(
    num=79, acabado=True, musica="lofi", tema=TEMA,
    gancho=[("JESÚS CANTÓ", WHITE), ("LA NOCHE", DORADO), ("ANTES DE LA CRUZ", WHITE)],
    gancho_hasta="Despues",
    error="cantaron",
    sello=("¡CANTARON!", TERRA),
    sello_sfx="chime",
    fondos=[(None, 162), ("Despues", 159), ("Pascua", 162)],
    vivo=True, transicion="fundido", ambiente="luces",
    poses=[(None, "señala_arriba"), ("Despues", "explica"), ("cantaron", "brazos_arriba"), ("Pascua", "explica"),
           ("Conocias", "señala")],
    caras=[(None, None, "neutral"), ("cantaron", None, "feliz")],
    cards=[
        heroe(cena, "Despues", x=705, w=480, h=400, y=1050),
        tarjeta("Despues", "Pascua", "MATEO 26:30", "CANTARON UN HIMNO", TERRA, s1=48, s2=36, w=600, h=180),
        tarjeta("Pascua", "Conocias", "PASCUA JUDÍA", "SE CANTABAN SALMOS", TERRA, s1=48, s2=36, w=600, h=180),
        pregunta_card("Conocias", "¿Conocías este", "detalle?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
