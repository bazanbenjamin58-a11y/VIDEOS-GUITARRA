"""76 El profeta que pidió un músico — Historias de la Biblia, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=76, nombre="El profeta que pidió un músico", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Un profeta pidió música antes de hablar. Le preguntaron qué hacer y Eliseo dijo: ¡Tráiganme un músico! Y mientras el músico tocaba, la mano del Señor vino sobre él. Segunda de Reyes tres, quince. ¿Vos también te inspirás con música?",
           sub=SUB)

def lira(tp, w, h, t, ki):
    cx, cy = w / 2, h / 2 + 10
    tp.line([(cx - 90, cy + 120), (cx - 120, cy - 60), (cx - 80, cy - 130)], 16, MADERA)
    tp.line([(cx + 90, cy + 120), (cx + 120, cy - 60), (cx + 80, cy - 130)], 16, MADERA)
    tp.line([(cx - 100, cy - 100), (cx + 100, cy - 100)], 14, MADERA)
    tp.rect(cx - 100, cy + 100, cx + 100, cy + 140, fill=MADERA, r=10)
    for j in range(6):
        x = cx - 60 + j * 24
        tp.line([(x + 1.5 * math.sin(t * 30 + j), cy - 95), (x, cy + 100)], 3, TINTA)
    notas(tp, cx + 110, cy - 100, t, TERRA)
    tp.text(w / 2, 40, "EL TAÑEDOR", "arialblack", 40, TERRA)


SPEC = dict(
    num=76, acabado=True, musica="lofi", tema=TEMA,
    gancho=[("UN PROFETA", WHITE), ("PIDIÓ", DORADO), ("UN MÚSICO", WHITE)],
    gancho_hasta="preguntaron",
    error="Traiganme",
    sello=("¡UN MÚSICO!", TERRA),
    sello_sfx="chime",
    fondos=[(None, 123), ("preguntaron", 94), ("Segunda", 112)],
    vivo=True, transicion="barrido", ambiente="hojas",
    poses=[(None, "piensa"), ("preguntaron", "explica"), ("Traiganme", "señala_arriba"), ("mientras", "explica"),
           ("Segunda", "explica"), ("Vos", "señala")],
    toca=[("mientras", "Segunda", "criolla")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(lira, "preguntaron", x=705, w=480, h=400, y=1050),
        tarjeta("preguntaron", "mientras", "ELISEO", "PROFETA", TERRA, s1=52, s2=40, w=540, h=180),
        tarjeta("Segunda", "Vos", "2 REYES 3:15", "MIENTRAS EL MÚSICO TOCABA", TERRA, s1=46, s2=30, w=640, h=180),
        pregunta_card("Vos", "¿Vos también te", "inspirás con música?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
