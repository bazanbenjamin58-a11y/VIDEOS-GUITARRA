"""58 Riffs famosos con 5 cuerdas (Keith Richards) — fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE, YEL, NAVY, PINK
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
TT = {}
NEGRO = (18, 18, 22)
ROJO = (255, 50, 70)

CFG = dict(num=58, nombre="Riffs famosos con 5 cuerdas", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="¿Sabías que algunos de los riffs más famosos del rock se tocan con cinco cuerdas? Keith Richards le "
                 "saca la sexta cuerda a la guitarra y la afina en Sol abierto. ¡Así salen Start Me Up y Brown Sugar! "
                 "¿Vos le sacarías una cuerda a tu guitarra?",
           sub=dict(comun.SUB, hi=ROJO, stroke_col=NEGRO, shadow=NEGRO))


def cinco(tp, w, h, t, ki):
    tp.text(w / 2, 50, "5 CUERDAS", "arialblack", 50, YEL)
    y0, y1 = 120, h - 50
    for i in range(6):
        y = y0 + i * (y1 - y0) / 5
        grosor = 4 + i * 1.6
        col = (235, 205, 150) if i > 2 else (220, 220, 230)
        if i == 5:
            k = smooth(ramp(t, 0.5, 0.6))
            yy = y + 160 * k * k
            tp.line([(50, y), (w - 50, yy)], grosor, (200, 190, 170))
            if k > 0.3:
                tp.line([(w / 2 - 34, y - 34), (w / 2 + 34, y + 34)], 10, ROJO)
                tp.line([(w / 2 + 34, y - 34), (w / 2 - 34, y + 34)], 10, ROJO)
        else:
            tp.line([(50, y), (w - 50, y + 3 * math.sin(t * 40 + i))], grosor, col)


SPEC = dict(
    num=58, acabado=True, musica="rock",
    tema=dict(barra=NEGRO, num=ROJO, num_txt=WHITE, gancho_borde=NEGRO, card=(26, 24, 32), borde=ROJO, tinta=WHITE,
              estilo="neon", acento=YEL),
    gancho=[("RIFFS FAMOSOS", WHITE), ("CON 5 CUERDAS", ROJO)],
    gancho_hasta="Keith",
    error="saca",
    sello=("¡AFUERA!", ROJO),
    fondos=[(None, 32), ("Keith", 7), ("Asi", 31)],
    poses=[(None, "señala_arriba"), ("Keith", "explica"), ("saca", "susto"), ("afina", "explica"),
           ("Asi", "festeja"), ("sacarias", "señala")],
    toca=[("Asi", "sacarias", "crema")],
    caras=[("Asi", None, "feliz")],
    cards=[
        heroe(cinco, "Keith", x=705, w=480, h=420),
        tarjeta("Keith", "Asi", "KEITH RICHARDS", "AFINA EN SOL ABIERTO", ROJO, s1=42, s2=34, w=620, h=180),
        tarjeta("Asi", "sacarias", "START ME UP", "BROWN SUGAR", YEL, s1=46, s2=46, w=560, h=190),
        pregunta_card("sacarias", "¿Le sacarías una cuerda", "a tu guitarra?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
