"""69 Cuerdas nuevas que se desafinan — principiantes, fórmula nueva + voz enérgica."""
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
NEGRO = (18, 18, 22)
CIAN = (60, 200, 230)

CFG = dict(num=69, nombre="Cuerdas nuevas que se desafinan", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="¿Cuerdas nuevas y la guitarra se desafina a cada rato? ¡No está rota! Las cuerdas nuevas se estiran "
                 "los primeros días. Truco: afiná, tirá suave de cada cuerda hacia arriba y volvé a afinar. Repetilo "
                 "dos o tres veces. ¿A vos te pasó?",
           sub=dict(comun.SUB, hi=CIAN, stroke_col=NEGRO, shadow=NEGRO))


def afinador(tp, w, h, t, ki):
    cx, cy, r = w / 2, h / 2 + 60, 170
    tp.text(w / 2, 50, "DESAFINADA", "arialblack", 44, (255, 80, 90))
    for j in range(11):
        a = math.radians(-150 + j * 12)
        tp.line([(cx + r * math.cos(a), cy + r * math.sin(a)), (cx + (r - 26) * math.cos(a), cy + (r - 26) * math.sin(a))],
                5, (230, 230, 240) if j != 5 else (90, 220, 120))
    a = math.radians(-90 + 45 * math.sin(t * 7) * math.exp(-0.2 * t) + 20)
    tp.line([(cx, cy), (cx + (r - 30) * math.cos(a), cy + (r - 30) * math.sin(a))], 8, (255, 80, 90))
    tp.circle(cx, cy, 14, fill=WHITE)


def pasos(tp, w, h, t, ki):
    filas = (("afina", "Afiná"), ("tira", "Tirá suave"), ("volve", "Volvé a afinar"))
    tp.text(w / 2, 44, "EL TRUCO", "arialblack", 42, CIAN)
    for i, (k, a) in enumerate(filas):
        kk = pop(t, TT[k] - 0.1, 0.35)
        if kk <= 0:
            continue
        y = 120 + i * 84
        tp.circle(56, y, 26 * kk, fill=CIAN)
        tp.text(56, y, str(i + 1), "arialblack", 30 * kk, NEGRO)
        tp.text(105, y, a, "arialblack", 40 * kk, WHITE, anchor="lm")
    kk = pop(t, TT["Repetilo"] - 0.1, 0.35)
    if kk > 0:
        tp.text(w / 2, h - 34, "x2 o x3", "arialblack", 38 * kk, YEL)


SPEC = dict(
    num=69, acabado=True, musica="rock",
    tema=dict(barra=NEGRO, num=CIAN, num_txt=NEGRO, gancho_borde=NEGRO, card=(26, 24, 32), borde=CIAN, tinta=WHITE,
              estilo="neon", acento=CIAN),
    gancho=[("¿CUERDAS NUEVAS", WHITE), ("Y SE DESAFINA?", CIAN)],
    gancho_hasta="estiran",
    error="rota",
    sello=("¡TRANQUI!", (40, 180, 90)),
    sello_sfx="chime",
    fondos=[(None, 14), ("estiran", 10), ("Truco", 8)],
    poses=[(None, "susto"), ("rota", "encoge"), ("estiran", "explica"), ("Truco", "señala_arriba"),
           ("Repetilo", "explica"), ("paso", "señala")],
    toca=[("tira", "Repetilo", "crema")],
    caras=[(None, "rota", "preocupa"), ("Truco", None, "feliz")],
    cards=[
        heroe(afinador, "estiran", x=705, w=480, h=420),
        tarjeta("estiran", "Truco", "CUERDAS NUEVAS", "SE ESTIRAN", CIAN, s1=44, s2=48, w=580, h=180),
        dict(a="Truco", b="paso", x=570, y=600, w=620, h=360, ang=-1.5, shadow=CIAN, draw=pasos),
        pregunta_card("paso", "¿A vos te", "pasó?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt=dict(afina="afina", tira="tira", volve="volve",
                                                                    Repetilo="Repetilo"))
