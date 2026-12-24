"""87 Salomón compuso 1005 canciones — Historias de la Biblia, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=87, nombre="Salomón compuso 1005 canciones", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Salomón no solo fue sabio: ¡compuso mil cinco canciones! Lo dice Primera de Reyes cuatro, treinta y dos: tres mil proverbios y mil cinco cantares. Si sacara un tema por semana, tardaría casi veinte años en publicarlas todas. ¿Cuántas canciones compusiste vos?",
           sub=SUB)

def partituras(tp, w, h, t, ki):
    n = int(round(1005 * smooth(ramp(t, 0.3, 2.8))))
    tp.text(w / 2, 58, f"{n:,}".replace(",", "."), "arialblack", 70, TERRA)
    for j in range(7):
        x0 = 52 + j * 40
        y0 = 118 + 5 * math.sin(t * 3 + j)
        tp.rect(x0, y0, x0 + 140, y0 + 186, fill=(250, 245, 230), outline=TINTA, w=4, r=6)
        for l in range(5):
            tp.line([(x0 + 12, y0 + 36 + l * 12), (x0 + 128, y0 + 36 + l * 12)], 2, (130, 110, 90), cap=False)
        tp.text(x0 + 44, y0 + 122, "♪", "arialblack", 46, TERRA)
    tp.text(w / 2, h - 32, "CANCIONES", "arialblack", 38, TINTA)


SPEC = dict(
    num=87, acabado=True, musica="blues", tema=TEMA,
    gancho=[("SALOMÓN COMPUSO", WHITE), ("1.005", DORADO), ("CANCIONES", WHITE)],
    gancho_hasta="Primera",
    error="cinco",
    sello=("¡1.005!", TERRA),
    sello_sfx="boom",
    fondos=[(None, 95), ("Primera", 153), ("sacara", 87)],
    vivo=True, transicion="circulo", ambiente="notas",
    poses=[(None, "señala_arriba"), ("cinco", "brazos_arriba"), ("Primera", "explica"), ("sacara", "piensa"),
           ("veinte", "susto"), ("Cuantas", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(partituras, "Primera", x=705, w=480, h=400, y=1050),
        tarjeta("Primera", "sacara", "1 REYES 4:32", "3.000 PROVERBIOS Y 1.005 CANTARES", TERRA, s1=50, s2=28, w=640, h=180),
        tarjeta("sacara", "Cuantas", "UN TEMA POR SEMANA", "= CASI 20 AÑOS", TERRA, s1=40, s2=44, w=600, h=180),
        pregunta_card("Cuantas", "¿Cuántas canciones", "compusiste vos?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
