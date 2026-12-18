"""67 ¿Los ángeles cantaron en Navidad? — Historias de la Biblia, fórmula nueva + voz enérgica."""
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

CFG = dict(num=67, nombre="¿Los ángeles cantaron?", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="¿Los ángeles cantaron cuando nació Jesús? ¡Leé bien! Lucas cuenta que una multitud de ángeles alababa "
                 "a Dios y decía: ¡Gloria a Dios en las alturas! Dice decían, no cantaban. Pero los villancicos lo "
                 "cantan igual. ¿Vos lo sabías?",
           sub=SUB)


def angel(tp, w, h, t, ki):
    cx, cy = w / 2, h / 2 + 20
    for s in (-1, 1):
        a = 10 * math.sin(t * 5)
        tp.poly([(cx, cy - 10), (cx + s * 170, cy - 110 + a), (cx + s * 190, cy - 20 + a), (cx + s * 120, cy + 60)],
                fill=(250, 245, 230), outline=DORADO, w=4)
    tp.ellipse(cx - 70, cy - 150, cx + 70, cy - 120, outline=DORADO, w=8)
    tp.circle(cx, cy - 70, 46, fill=(245, 215, 180), outline=TINTA, w=4)
    tp.poly([(cx - 60, cy + 150), (cx + 60, cy + 150), (cx + 30, cy - 20), (cx - 30, cy - 20)], fill=WHITE,
            outline=TINTA, w=4)
    k = pop(t, 0.6, 0.4)
    if k > 0:
        tp.text(cx + 130, cy - 140, "♪", "arialblack", 64 * k, DORADO)
        tp.text(cx - 130, cy - 150, "?", "arialblack", 64 * k, TERRA)


SPEC = dict(
    num=67, acabado=True, musica="pop", tema=TEMA,
    gancho=[("¿LOS ÁNGELES", WHITE), ("CANTARON?", DORADO)],
    gancho_hasta="Lucas",
    error="decian",
    sello=("¡DECÍAN!", TERRA),
    fondos=[(None, 20), ("Lucas", 27), ("villancicos", 24)],
    poses=[(None, "piensa"), ("Lee", "señala_arriba"), ("Lucas", "explica"), ("Gloria", "brazos_arriba"),
           ("decian", "susto"), ("villancicos", "festeja"), ("sabias", "señala")],
    caras=[("villancicos", None, "feliz")],
    cards=[
        heroe(angel, "Lucas", x=705, w=480, h=440),
        tarjeta("Lucas", "decian", "LUCAS 2:13-14", "\"GLORIA A DIOS\"", TERRA, s1=44, s2=42, w=600, h=180),
        tarjeta("decian", "sabias", "DICE \"DECÍAN\"", "NO \"CANTABAN\"", TERRA, s1=44, s2=44, w=580, h=180),
        pregunta_card("sabias", "¿Vos lo", "sabías?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
