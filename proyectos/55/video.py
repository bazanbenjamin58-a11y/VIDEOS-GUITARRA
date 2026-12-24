"""55 Solos con dos dedos (Django Reinhardt) — fórmula nueva, blues, cuaderno."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
TT = {}
TINTA = (30, 40, 80)
ROJO = (225, 50, 60)
PIEL = (235, 190, 150)
GASA = (235, 235, 240)

CFG = dict(num=55, nombre="Solos con dos dedos", voz="Charon", rate="+6%", max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Hacía solos de jazz… con solo dos dedos. Django Reinhardt se quemó la mano izquierda en un incendio, "
                 "y dos dedos le quedaron casi inútiles. Los médicos creían que no iba a volver a tocar. Inventó su "
                 "propia técnica y se volvió leyenda. ¿Vos te hubieras rendido?",
           sub=dict(comun.SUB, hi=(255, 90, 100), stroke_col=TINTA, shadow=TINTA))


def mano(tp, w, h, t, ki):
    tp.text(w / 2, 46, "MANO IZQUIERDA", "arialblack", 38, TINTA)
    cx, by = w / 2, h - 40
    tp.rect(cx - 110, by - 150, cx + 110, by, fill=PIEL, outline=TINTA, w=5, r=40)
    k = pop(t, 0.3, 0.4)
    largos = (105, 125, 115, 80)
    for j, L in enumerate(largos):
        x = cx - 80 + j * 53
        sirve = j < 2
        top = by - 140 - L
        tp.rect(x - 22, top, x + 22, by - 120, fill=PIEL if sirve else GASA, outline=TINTA, w=5, r=22)
        if not sirve:
            for y in range(int(top + 20), int(by - 125), 22):
                tp.line([(x - 20, y), (x + 20, y + 8)], 3, (190, 190, 200))
        elif k > 0:
            tp.circle(x, top - 30, 20 * k, fill=(255, 196, 40))
            tp.line([(x - 9 * k, top - 30), (x - 2 * k, top - 22), (x + 10 * k, top - 40)], 5, TINTA)
    tp.rect(cx + 100, by - 120, cx + 170, by - 70, fill=PIEL, outline=TINTA, w=5, r=22)


SPEC = dict(
    num=55,
    acabado=True,
    musica="blues",
    tema=dict(barra=TINTA, num=ROJO, num_txt=WHITE, gancho_borde=TINTA, card=WHITE, borde=TINTA, tinta=TINTA,
              estilo="cuaderno", acento=ROJO),
    gancho=[("SOLOS CON", WHITE), ("DOS DEDOS", ROJO)],
    gancho_hasta="Django",
    error="leyenda",
    sello=("¡LEYENDA!", (40, 160, 90)),
    sello_sfx="chime",
    fondos=[(None, 142), ("incendio", 93), ("Invento", 91)],
    vivo=True, transicion="persiana", ambiente="luces",
    poses=[(None, "señala_arriba"), ("Django", "explica"), ("incendio", "susto"), ("medicos", "encoge"),
           ("Invento", "explica"), ("leyenda", "festeja"), ("Vos", "señala")],
    toca=[("Invento", "leyenda", "crema")],
    caras=[("incendio", "Invento", "preocupa"), ("leyenda", None, "feliz")],
    cards=[
        heroe(mano, "Django", x=705, w=480, h=440),
        tarjeta("Django", "medicos", "DJANGO REINHARDT", "JAZZ · FRANCIA", ROJO, s1=42, s2=38, w=620, h=180),
        tarjeta("medicos", "Invento", "LOS MÉDICOS:", "\"NO VA A TOCAR\"", ROJO, s1=40, s2=42, w=600, h=180),
        pregunta_card("Vos", "¿Vos te hubieras", "rendido?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
