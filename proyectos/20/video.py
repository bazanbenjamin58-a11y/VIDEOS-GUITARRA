"""20 La estafa de la seña — guion de Drive, formato nuevo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import PINK, GREEN, RED, YEL, NAVY, WHITE
from formato36 import tarjeta, cta_card
TT = {}
BLUE = (70, 110, 230)
ORANGE = (240, 130, 30)

CFG = dict(num=20, nombre="La estafa de la seña", voz="Charon", rate="+8%", max_voz=25.0, max_dur=27.0, tail=1.2,
           texto="La estafa más común al comprar una guitarra por internet: tengo muchos interesados, mandame una "
                 "seña y te la guardo. Mandás la plata y desaparece. ¿Señar para asegurarla? ¡Error! No pagues nada "
                 "sin verla en persona. Si es por envío, usá un sistema con protección al comprador. Y si te apuran, "
                 "desconfiá. Mandáselo a ese amigo que está por señar una guitarra.",
           sub=comun.SUB)
GRIS = (150, 150, 160)


def chat(tp, w, h, t, ki):
    gone = t > TT["desaparece"]
    tp.rect(0, 0, w, 70, fill=(40, 45, 60), r=34)
    tp.circle(52, 35, 22, fill=GRIS if gone else (90, 200, 120))
    tp.text(90, 35, "Vendedor" + ("  (bloqueado)" if gone else "  en línea"), "arialblack", 26,
            (200, 200, 210) if gone else WHITE, anchor="lm")
    msgs = [("interesados", "Tengo muchos interesados"), ("sena", "Mandame una seña"), ("guardo", "y te la guardo")]
    for i, (k, txt) in enumerate(msgs):
        kk = pop(t, TT[k] - 0.1, 0.3)
        if kk <= 0:
            continue
        y = 100 + i * 66
        tw = tp.textsize(txt, "arialblack", 28)[0]
        tp.rect(30, y, 30 + (tw + 40) * kk, y + 52, fill=(GRIS if gone else (230, 236, 255)), r=22)
        if kk > 0.6:
            tp.text(50, y + 27, txt, "arialblack", 28, NAVY, anchor="lm")
    if gone:
        kk = pop(t, TT["desaparece"], 0.3)
        tp.circle(w - 70, 190, 50 * kk, fill=RED)
        tp.line([(w - 95, 165), (w - 45, 215)], 10 * kk, WHITE)
        tp.line([(w - 95, 215), (w - 45, 165)], 10 * kk, WHITE)


SPEC = dict(
    num=20,
    gancho=[("LA ESTAFA", YEL), ("DE LA SEÑA", WHITE)],
    gancho_hasta="interesados",
    error=("Error", 0),
    fondos=[(None, 23), ("desaparece", 21), ("pagues", 24)],
    poses=[("estafa", "explica"), ("interesados", "piensa"), ("desaparece", "susto"), ("Señar", "piensa"),
           ("pagues", "señala"), ("envio", "explica"), ("apuran", "manos_cadera")],
    caras=[("desaparece", "pagues", "preocupa")],
    cards=[
        dict(a="interesados", b="Señar", x=570, y=560, w=620, h=300, ang=-2, shadow=RED, draw=chat),
        tarjeta("pagues", "apuran", "REGLA DE ORO", "verla en persona", GREEN, ("check", True), s1=44, s2=34),
        tarjeta("envio", "apuran", "Por envío:", "protección al comprador", BLUE, ("check", True), y=820, w=560, s1=34, s2=28),
        tarjeta("apuran", "Mandaselo", "Si te apuran,", "desconfiá", RED, ("clock",), s1=40, s2=46),
        cta_card("Mandaselo", "a ese amigo que está", "por señar una guitarra"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(
    SPEC, TT, tt=dict(interesados="interesados", sena=("seña", 0), guardo="guardo", desaparece="desaparece"),
    extra=lambda ctx: [(TT["desaparece"], sfx("whoosh", 0.5), 0.4)])
