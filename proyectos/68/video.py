"""68 David bailó con todas sus fuerzas — Historias de la Biblia, fórmula nueva + voz enérgica."""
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

CFG = dict(num=68, nombre="El rey que bailó en la calle", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Un rey bailando en la calle, ¡con todas sus fuerzas! Cuando llevaron el arca a Jerusalén, David y el "
                 "pueblo festejaban con arpas, panderos y címbalos. Y David danzaba con toda su fuerza. Segunda de "
                 "Samuel, capítulo seis. ¿Vos bailás con tu música?",
           sub=SUB)


def corona(tp, w, h, t, ki):
    cx, cy = w / 2, h / 2 + 10 + 16 * abs(math.sin(t * 6))
    ang = 10 * math.sin(t * 6)
    pts = [(-130, 60), (-130, -40), (-70, 10), (0, -80), (70, 10), (130, -40), (130, 60)]
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    tp.poly([(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts], fill=DORADO, outline=TINTA, w=6)
    for j in range(3):
        a = (t * 1.2 + j * 0.33) % 1
        tp.text(70 + j * 160, h - 60 - 200 * a, "♪", "arialblack", 48, TERRA)
    tp.text(w / 2, 52, "¡A BAILAR!", "arialblack", 46, TERRA)


def instrumentos(tp, w, h, t, ki):
    tp.text(w / 2, 46, "LA FIESTA", "arialblack", 42, TERRA)
    items = (("arpas", "ARPAS"), ("panderos", "PANDEROS"), ("cimbalos", "CÍMBALOS"))
    for i, (k, lab) in enumerate(items):
        kk = pop(t, TT[k] - 0.1, 0.35)
        if kk <= 0:
            continue
        x = 110 + i * 200
        y = 190 + 8 * math.sin(t * 8 + i)
        if i == 0:
            tp.line([(x - 40, y + 50), (x - 30, y - 60), (x + 40, y - 40), (x + 30, y + 50), (x - 40, y + 50)], 10, MADERA)
            for j in range(4):
                tp.line([(x - 25 + j * 16, y - 45), (x - 25 + j * 16, y + 45)], 3, TINTA)
        elif i == 1:
            tp.circle(x, y, 56 * kk, fill=(230, 200, 150), outline=MADERA, w=10)
        else:
            tp.ellipse(x - 70 * kk, y - 30, x - 5, y + 10, fill=DORADO, outline=TINTA, w=4)
            tp.ellipse(x + 5, y - 10, x + 70 * kk, y + 30, fill=DORADO, outline=TINTA, w=4)
        tp.text(x, y + 100, lab, "arialblack", 30 * kk, TINTA)


SPEC = dict(
    num=68, acabado=True, musica="pop", tema=TEMA,
    gancho=[("UN REY BAILANDO", WHITE), ("EN LA CALLE", DORADO)],
    gancho_hasta="Cuando",
    error="danzaba",
    sello=("¡CON TODO!", TERRA),
    fondos=[(None, 164), ("Cuando", 112), ("Segunda", 95)],
    vivo=True, transicion="barrido", ambiente="notas",
    poses=[(None, "festeja"), ("Cuando", "explica"), ("arpas", "brazos_arriba"), ("danzaba", "festeja"),
           ("Segunda", "explica"), ("bailas", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(corona, "Cuando", x=705, w=480, h=420),
        tarjeta("Cuando", "arpas", "EL ARCA", "LLEGA A JERUSALÉN", TERRA, s1=48, s2=36, w=600, h=180),
        dict(a="arpas", b="Segunda", x=570, y=600, w=620, h=360, ang=-1.5, shadow=TERRA, draw=instrumentos),
        tarjeta("Segunda", "bailas", "2 SAMUEL 6", "DAVID DANZABA", TERRA, s1=48, s2=40, w=560, h=180),
        pregunta_card("bailas", "¿Vos bailás", "con tu música?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt=dict(arpas="arpas", panderos="panderos",
                                                                    cimbalos="cimbalos"))
