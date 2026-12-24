"""61 3 señales de que estás mejorando — fórmula nueva + voz enérgica, principiantes."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE, YEL, NAVY, PINK
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
TT = {}
TIZA = (240, 240, 230)
VERDE_P = (40, 70, 55)
NAR = (255, 170, 60)
VERDE = (90, 210, 120)

CFG = dict(num=61, nombre="3 señales de que estás mejorando", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Tres señales de que estás mejorando en la guitarra, ¡aunque no lo notes! Uno: ya no te duelen los "
                 "dedos. Dos: cambiás de acorde sin mirar. Tres: escuchás una canción y pensás: ¿cómo se tocará? "
                 "¿Cuántas tenés vos?",
           sub=dict(comun.SUB, hi=NAR, stroke_col=(20, 30, 25), shadow=(20, 30, 25)))


def barra_nivel(tp, w, h, t, ki):
    tp.text(w / 2, 56, "TU NIVEL", "arialblack", 50, NAR)
    k = smooth(ramp(t, 0.3, 2.2))
    x0, x1, y = 50, w - 50, h / 2 + 10
    tp.rect(x0, y - 40, x1, y + 40, fill=(25, 45, 35), outline=TIZA, w=5, r=40)
    if k > 0.02:
        tp.rect(x0 + 8, y - 32, x0 + 8 + (x1 - x0 - 16) * k, y + 32, fill=VERDE, r=32)
    tp.text(w / 2, y + 100, f"{int(k * 100)}%", "arialblack", 54, TIZA)


def senales(tp, w, h, t, ki):
    filas = (("Uno", "Sin dolor en los dedos"), ("Dos", "Cambio sin mirar"), ("Tres", "¿Cómo se tocará?"))
    tp.text(w / 2, 44, "3 SEÑALES", "arialblack", 42, NAR)
    for i, (k, a) in enumerate(filas):
        kk = pop(t, TT[k] - 0.1, 0.35)
        if kk <= 0:
            continue
        y = 120 + i * 88
        tp.circle(56, y, 28 * kk, fill=VERDE)
        tp.line([(44, y), (53, y + 10), (70, y - 12)], 6, VERDE_P)
        tp.text(105, y, a, "arialblack", 38 * kk, TIZA, anchor="lm")


SPEC = dict(
    num=61, acabado=True, musica="pop",
    tema=dict(barra=VERDE_P, num=NAR, num_txt=VERDE_P, gancho_borde=VERDE_P, card=VERDE_P, borde=(150, 100, 60),
              tinta=TIZA, estilo="pizarra", acento=NAR),
    gancho=[("3 SEÑALES DE QUE", WHITE), ("ESTÁS MEJORANDO", NAR)],
    gancho_hasta="Uno",
    error=None,
    fondos=[(None, 84), ("Dos", 114), (("Tres", 1), 93)],
    vivo=True, transicion="barrido", ambiente="notas",
    poses=[(None, "festeja"), ("Uno", "explica"), ("Dos", "señala_arriba"), (("Tres", 1), "piensa"),
           ("Cuantas", "señala")],
    toca=[("Dos", ("Tres", 1), "criolla")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(barra_nivel, "Uno", x=705, w=480, h=400),
        dict(a="Uno", b="Cuantas", x=570, y=600, w=620, h=360, ang=-1.5, shadow=NAR, draw=senales),
        pregunta_card("Cuantas", "¿Cuántas de estas", "tenés vos?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt=dict(Uno="Uno", Dos="Dos", Tres=("Tres", 1)))
