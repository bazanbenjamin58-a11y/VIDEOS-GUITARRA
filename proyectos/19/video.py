"""19 ¿Nueva o usada? — guion de Drive, formato nuevo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import PINK, GREEN, RED, YEL, NAVY, WHITE
from formato36 import tarjeta, cta_card
TT = {}
BLUE = (70, 110, 230)
ORANGE = (240, 130, 30)

CFG = dict(num=19, nombre="¿Nueva o usada?", voz="Charon", rate="+8%", max_voz=25.0, max_dur=27.0, tail=1.2,
           texto="¿Nueva o usada? Si comprás una nueva, el día que salís del negocio ya vale menos, como un auto. "
                 "Pero una usada en buen estado casi no pierde valor: si la comprás bien, después la vendés a un "
                 "precio parecido. ¿Usada es sinónimo de rota? ¡Error! Solo tenés que revisarla bien antes. "
                 "Mandáselo a ese amigo que no sabe si comprar nueva o usada.",
           sub=comun.SUB)


def precio(tp, w, h, t, ki):
    for i, (tit, col, cae) in enumerate((("NUEVA", BLUE, True), ("USADA", GREEN, False))):
        cx = w * (0.27 + 0.46 * i)
        k = pop(t, TT["nueva"] if i == 0 else TT["usada"], 0.35)
        if k <= 0:
            continue
        tp.text(cx, 46, tit, "arialblack", 40 * k, col)
        base = 230
        alto = 140
        if cae:
            u = smooth(ramp(t, TT["salis"], 1.2))
            fin = alto * (1 - 0.35 * u)
        else:
            u = smooth(ramp(t, TT["parecido"] - 0.6, 0.8))
            fin = alto * (1 - 0.06 * u)
        tp.rect(cx - 50, base - alto, cx + 50, base, fill=(232, 232, 240), r=10)
        tp.rect(cx - 50, base - fin * k, cx + 50, base, fill=col, r=10)
        if cae and u > 0.1:
            tp.poly([(cx + 70, base - 110), (cx + 100, base - 110), (cx + 85, base - 70)], fill=RED)
        tp.text(cx, base + 34, "vale menos" if cae else "casi igual", "arialblack", 28, RED if cae else GREEN)


SPEC = dict(
    num=19,
    gancho=[("¿NUEVA O", YEL), ("USADA?", WHITE)],
    gancho_hasta="salis",
    error=("Error", 0),
    fondos=[(None, 38), ("Pero", 19), ("Error", 29)],
    poses=[("comprás", "explica"), ("auto", "encoge"), ("Pero", "señala"), ("parecido", "festeja"),
           ("sinonimo", "piensa"), ("Error", "susto"), ("revisarla", "explica")],
    caras=[("auto", "Pero", "preocupa"), ("sinonimo", "revisarla", "preocupa")],
    cards=[
        dict(a="salis", b="sinonimo", x=570, y=560, w=620, h=300, ang=-2, shadow=NAVY, draw=precio),
        tarjeta("revisarla", "Mandaselo", "Usada no es rota", "revisala bien antes", GREEN, ("check", True), s1=42, s2=32),
        cta_card("Mandaselo", "a ese amigo que duda", "entre nueva o usada"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(
    SPEC, TT, tt=dict(nueva=("nueva", 1), usada=("usada", 1), salis="salis", parecido="parecido"))
