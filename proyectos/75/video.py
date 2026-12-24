"""75 La banda adelante del ejército — Historias de la Biblia, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=75, nombre="La banda adelante del ejército", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Un rey mandó a los cantores… ¡adelante del ejército! La Biblia cuenta que Josafat puso músicos a cantar al frente de la tropa, y cuando empezaron a alabar, los enemigos terminaron peleando entre ellos. Segunda de Crónicas veinte. ¿La conocías?",
           sub=SUB)

def tropa(tp, w, h, t, ki):
    tp.text(w / 2, 46, "LOS CANTORES", "arialblack", 38, TERRA)
    for j in range(6):
        x = w - 60 - j * 34
        tp.line([(x, h - 90), (x, 110)], 5, MADERA)
        tp.poly([(x - 10, 120), (x, 90), (x + 10, 120)], fill=(170, 170, 180))
    for j in range(3):
        x = 70 + j * 80
        y = h - 120 + 6 * math.sin(t * 8 + j)
        tp.circle(x, y - 70, 24, fill=(235, 190, 150), outline=TINTA, w=4)
        tp.rect(x - 26, y - 44, x + 26, y + 30, fill=(240, 235, 220), outline=TINTA, w=4, r=8)
    notas(tp, 60, h - 230, t, TERRA, n=4)
    tp.text(w / 2, h - 34, "2 CRÓNICAS 20", "arialblack", 36, TINTA)


SPEC = dict(
    num=75, acabado=True, musica="rock", tema=TEMA,
    gancho=[("LA BANDA", WHITE), ("ADELANTE DEL", DORADO), ("EJÉRCITO", WHITE)],
    gancho_hasta="Biblia",
    error="ejercito",
    sello=("¡A CANTAR!", TERRA),
    sello_sfx="boom",
    fondos=[(None, 112), ("Biblia", 94), ("enemigos", 123)],
    vivo=True, transicion="persiana", ambiente="notas",
    poses=[(None, "susto"), ("Biblia", "explica"), ("cantar", "brazos_arriba"), ("enemigos", "encoge"),
           ("Segunda", "explica"), ("conocias", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(tropa, "Biblia", x=705, w=480, h=400, y=1050),
        tarjeta("Biblia", "enemigos", "JOSAFAT", "REY DE JUDÁ", TERRA, s1=52, s2=40, w=560, h=180),
        tarjeta("enemigos", "conocias", "2 CRÓNICAS 20", "CANTORES AL FRENTE", TERRA, s1=46, s2=36, w=600, h=180),
        pregunta_card("conocias", "¿Conocías esta", "historia?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
