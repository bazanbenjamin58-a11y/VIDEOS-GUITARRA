"""56 Tu primer mes de guitarra — fórmula nueva, identificación del principiante, lo-fi, pizarrón."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE, YEL
from formato36 import pregunta_card, heroe
TT = {}
TIZA = (240, 240, 230)
VERDE_P = (40, 70, 55)
NAR = (255, 170, 60)

CFG = dict(num=56, nombre="Tu primer mes de guitarra", voz="Charon", rate="+6%", max_voz=17.0, max_dur=19.0,
           tail=1.2,
           texto="Tu primer mes de guitarra, sin filtro. Te duelen los dedos, hasta que se ponen duros. Tardás más en "
                 "afinar que en tocar. El Fa te hace dudar de todo. Y un día, sin darte cuenta, te sale tu primera "
                 "canción. ¿En qué etapa estás vos?",
           sub=dict(comun.SUB, hi=NAR, stroke_col=(20, 30, 25), shadow=(20, 30, 25)))


def calendario(tp, w, h, t, ki):
    tp.text(w / 2, 52, "MES 1", "arialblack", 54, NAR)
    n = int(clamp((t - 0.2) / 0.06, 0, 28))
    for d in range(28):
        x = 70 + (d % 7) * ((w - 140) / 6)
        y = 130 + (d // 7) * 66
        tp.text(x, y, str(d + 1), "arialblack", 26, TIZA)
        if d < n:
            tp.line([(x - 18, y - 16), (x + 18, y + 16)], 5, NAR)
            tp.line([(x + 18, y - 16), (x - 18, y + 16)], 5, NAR)


def etapas(tp, w, h, t, ki):
    filas = (("dedos", "Dedos que duelen", "😣"), ("afinar", "Afinar eterno", "🔧"), ("Fa", "El Fa", "😤"),
             ("cancion", "¡Primera canción!", "🎉"))
    tp.text(w / 2, 44, "LAS ETAPAS", "arialblack", 40, NAR)
    for i, (k, a, _) in enumerate(filas):
        kk = pop(t, TT[k] - 0.1, 0.35)
        if kk <= 0:
            continue
        y = 110 + i * 76
        col = YEL if i == 3 else TIZA
        tp.circle(54, y, 24 * kk, fill=NAR)
        tp.text(54, y, str(i + 1), "arialblack", 28 * kk, VERDE_P)
        tp.text(100, y, a, "arialblack", 38 * kk, col, anchor="lm")
        if i < 3 and TT[filas[i + 1][0]] < t:
            tp.line([(100, y), (100 + tp.textsize(a, "arialblack", 38)[0], y)], 5, NAR)


SPEC = dict(
    num=56,
    acabado=True,
    musica="lofi",
    tema=dict(barra=VERDE_P, num=NAR, num_txt=VERDE_P, gancho_borde=VERDE_P, card=VERDE_P, borde=(150, 100, 60),
              tinta=TIZA, estilo="pizarra", acento=NAR),
    gancho=[("TU PRIMER MES", NAR), ("DE GUITARRA", WHITE)],
    gancho_hasta="duelen",
    error=None,
    fondos=[(None, 114), ("afinar", 99), ("cancion", 93)],
    vivo=True, transicion="fundido", ambiente="luces",
    poses=[(None, "explica"), ("duelen", "susto"), ("afinar", "piensa"), ("Fa", "encoge"), ("cancion", "festeja"),
           ("etapa", "señala")],
    toca=[("Fa", "cancion", "criolla"), ("cancion", "etapa", "criolla")],
    caras=[("duelen", "afinar", "preocupa"), ("Fa", "cancion", "preocupa"), ("cancion", None, "feliz")],
    cards=[
        heroe(calendario, "duelen", x=705, w=480, h=420),
        dict(a="duelen", b="etapa", x=570, y=600, w=620, h=360, ang=-1.5, shadow=NAR, draw=etapas),
        pregunta_card("etapa", "¿En qué etapa", "estás vos?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt=dict(dedos="dedos", afinar="afinar", Fa="Fa",
                                                                    cancion="cancion"))
