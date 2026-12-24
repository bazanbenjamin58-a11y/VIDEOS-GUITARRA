"""50 Hendrix tocaba al revés — sección "Mito o verdad", música rock, tarjetas neón."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import YEL, NAVY, WHITE
from formato36 import tarjeta, cta_card
from personajes import guitar
TT = {}
NEGRO = (18, 18, 22)
ROJO = (255, 45, 70)
VERDE = (20, 170, 90)

CFG = dict(num=50, nombre="Hendrix tocaba al revés", voz="Charon", rate="+2%", max_voz=24.5, max_dur=26.5,
           tail=1.2,
           texto="¿Mito o verdad? Jimi Hendrix tocaba guitarras de diestro dadas vuelta. ¡Verdad! Era zurdo, y a sus "
                 "Stratocaster de diestro las daba vuelta y les cambiaba el orden de las cuerdas. Así, las perillas y "
                 "la palanca le quedaban arriba, y hasta el micrófono del puente quedaba inclinado al revés. "
                 "Mandáselo a ese amigo zurdo que dice que no consigue guitarra.",
           sub=dict(comun.SUB, hi=(255, 70, 90), stroke_col=NEGRO, shadow=NEGRO))


def giro(tp, w, h, t, ki):
    k = smooth(ramp(t, TT["vuelta"] - 0.2, 0.9))
    ang = -90 + 180 * k
    sc = 0.66 * (0.4 + 0.6 * abs(math.sin(math.radians(ang))))
    bx = w / 2 + 190 * (1 - 2 * k) * abs(math.sin(math.radians(ang)))
    guitar(tp, bx, h / 2 + 34, sc * 0.94, ang, "crema")
    tp.text(w / 2, 46, "ERA ZURDO", "arialblack", 46, WHITE, stroke=6, stroke_fill=(24, 24, 32))
    lab, col = ("DE DIESTRO", (170, 170, 185)) if k < 0.5 else ("DADA VUELTA", YEL)
    tp.text(w / 2, h - 36, lab, "arialblack", 36, col)


def cuerdas(tp, w, h, t, ki):
    k = smooth(ramp(t, TT["cuerdas"] - 0.1, 0.45))
    tp.text(w / 2, 44, "CUERDAS AL REVÉS", "arialblack", 40, WHITE)
    y0, y1 = 100, h - 60
    for i in range(6):
        ya = y0 + i * (y1 - y0) / 5
        yb = y0 + (5 - i) * (y1 - y0) / 5
        y = ya + (yb - ya) * k
        grosor = 11 - i * 1.6
        col = (235, 205, 150) if i < 3 else (220, 220, 230)
        vib = 3 * math.sin(t * 40 + i) * (1 - k)
        tp.line([(130, y), (w - 40, y + vib)], grosor, col)
        if i == 0:
            tp.text(70, y, "6ª", "arialblack", 30, ROJO)


def lista(tp, w, h, t, ki):
    filas = (("perillas", "Perillas", "ARRIBA"), ("palanca", "Palanca", "ARRIBA"),
             ("microfono", "Micrófono", "AL REVÉS"))
    tp.text(w / 2, 44, "EN SU GUITARRA", "arialblack", 40, WHITE)
    for i, (k, a, b) in enumerate(filas):
        kk = pop(t, TT[k] - 0.1, 0.35)
        if kk <= 0:
            continue
        y = 115 + i * 88
        tp.circle(56, y, 26 * kk, fill=ROJO)
        tp.text(56, y, str(i + 1), "arialblack", 30 * kk, WHITE)
        tp.text(105, y, a, "arialblack", 40 * kk, WHITE, anchor="lm")
        tp.text(w - 36, y, b, "arialblack", 40 * kk, YEL, anchor="rm")


SPEC = dict(
    acabado=True,
    num=50,
    musica="rock",
    tema=dict(barra=NEGRO, num=ROJO, num_txt=WHITE, gancho_borde=NEGRO, card=(26, 24, 32), borde=ROJO, tinta=WHITE,
              estilo="neon", acento=YEL),
    gancho=[("MITO O VERDAD", ROJO), ("¿HENDRIX", WHITE), ("AL REVÉS?", YEL)],
    gancho_hasta="Era",
    error=("Verdad", 1),
    sello=("¡VERDAD!", VERDE),
    sello_sfx="chime",
    fondos=[(None, 86), ("Stratocaster", 88), ("Asi", 103)],
    vivo=True, transicion="barrido", ambiente="luces",
    poses=[(("Verdad", 1), "festeja"), ("zurdo", "explica"), ("cuerdas", "señala_arriba"), ("Asi", "explica"),
           ("microfono", "brazos_arriba"), ("Mandaselo", "señala")],
    toca=[(None, ("Verdad", 1), "crema")],
    caras=[(("Verdad", 1), None, "feliz")],
    cards=[
        dict(a="zurdo", b="cambiaba", x=570, y=600, w=600, h=380, ang=-1.5, shadow=ROJO, draw=giro),
        dict(a="cambiaba", b="Asi", x=570, y=600, w=600, h=360, ang=1.5, shadow=ROJO, draw=cuerdas),
        dict(a="Asi", b="Mandaselo", x=570, y=600, w=620, h=360, ang=-1.5, shadow=ROJO, draw=lista),
        cta_card("Mandaselo", "a ese amigo zurdo que", "dice que no consigue guitarra"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt=dict(vuelta=("vuelta", 1), cuerdas="cuerdas",
                                                                    perillas="perillas", palanca="palanca",
                                                                    microfono="microfono"))
