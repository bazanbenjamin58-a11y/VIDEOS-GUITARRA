"""66 Noche de paz se estrenó con una guitarra — Navidad, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE, YEL, NAVY, PINK
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
TT = {}
TINTA = (70, 40, 20)
DORADO = (214, 160, 60)
TERRA = (180, 80, 40)
MADERA = (150, 95, 50)
ROJO_N = (200, 40, 50)
VERDE_N = (40, 130, 70)
TEMA = dict(barra=(95, 52, 25), num=DORADO, num_txt=(50, 25, 10), gancho_borde=(70, 38, 18), card=(242, 228, 196),
            borde=(120, 75, 35), tinta=TINTA, estilo="pergamino", acento=TERRA)
SUB = dict(comun.SUB, hi=(255, 196, 90), stroke_col=(60, 30, 12), shadow=(60, 30, 12))
TEMA_N = dict(TEMA, acento=ROJO_N, num=ROJO_N, num_txt=WHITE)

CFG = dict(num=66, nombre="Noche de paz con guitarra", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Noche de paz, el villancico más famoso del mundo, se estrenó… ¡con una guitarra! Fue en Nochebuena de "
                 "mil ochocientos dieciocho, en un pueblito de Austria. Joseph Mohr cantó y la acompañó en guitarra. "
                 "¿Te animás a tocarla esta Navidad?",
           sub=dict(SUB, hi=(255, 120, 110)))


def estrella(tp, cx, cy, r, col):
    pts = []
    for j in range(10):
        a = -math.pi / 2 + j * math.pi / 5
        rr = r if j % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    tp.poly(pts, fill=col)


def nochebuena(tp, w, h, t, ki):
    guitar(tp, w / 2, h / 2 + 40, 0.6, -90 + 5 * math.sin(t * 3), "criolla")
    for j, (x, y) in enumerate(((70, 120), (w - 70, 140), (90, h - 80), (w - 80, h - 90))):
        estrella(tp, x, y, 26 + 6 * math.sin(t * 4 + j), DORADO)
    tp.text(w / 2, h - 36, "1818", "arialblack", 40, VERDE_N)


SPEC = dict(
    num=66, acabado=True, musica="pop", tema=TEMA_N,
    gancho=[("NOCHE DE PAZ", WHITE), ("SE ESTRENÓ", ROJO_N), ("¡CON GUITARRA!", WHITE)],
    gancho_hasta="Fue",
    error="guitarra",
    sello=("¡GUITARRA!", VERDE_N),
    sello_sfx="chime",
    fondos=[(None, 24), ("Fue", 20), ("Joseph", 27)],
    poses=[(None, "señala_arriba"), ("guitarra", "festeja"), ("Fue", "explica"), ("Joseph", "explica"),
           ("animas", "señala")],
    toca=[("Joseph", "animas", "criolla")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(nochebuena, "Fue", x=705, w=480, h=400, y=1040),
        tarjeta("Fue", "Joseph", "NOCHEBUENA DE 1818", "OBERNDORF, AUSTRIA", ROJO_N, s1=38, s2=36, w=620, h=180),
        tarjeta("Joseph", "animas", "JOSEPH MOHR", "VOZ Y GUITARRA", VERDE_N, s1=46, s2=40, w=580, h=180),
        pregunta_card("animas", "¿Te animás a tocarla", "esta Navidad?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
