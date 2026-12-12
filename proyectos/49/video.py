"""49 Las uñas del guitarrista clásico — formato nuevo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import PINK, GREEN, RED, YEL, NAVY, WHITE
from formato36 import tarjeta, cta_card
TT = {}
BLUE = (70, 110, 230)
SKIN = (240, 196, 160)
SKIN_D = (205, 150, 115)
NAIL = (255, 236, 236)

CFG = dict(num=49, nombre="Las uñas del guitarrista clásico", voz="Charon", rate="+8%", max_voz=24.5, max_dur=26.5,
           tail=1.2,
           texto="¿El guitarrista clásico tiene las uñas largas por descuido? ¡Error! Son sus púas. En la mano "
                 "derecha las lima con cuidado: tocar con yema y uña da un sonido más claro y con más volumen. En "
                 "la mano izquierda, en cambio, van bien cortas, para apretar las cuerdas con la punta del dedo. "
                 "Mandáselo a ese amigo que se muerde las uñas.",
           sub=comun.SUB)


def dedo(tp, cx, by, larga, t, k):
    """un dedo visto de frente con su uña; larga=True sobresale."""
    w, h = 74, 190
    tp.rect(cx - w / 2, by - h, cx + w / 2, by, fill=SKIN, outline=SKIN_D, w=4, r=36)
    ext = (34 if larga else 0) * k
    tp.ellipse(cx - 26, by - h - ext + 8, cx + 26, by - h + 64, fill=NAIL, outline=SKIN_D, w=4)
    if larga and k > 0.6:
        lim = 0.5 + 0.5 * math.sin(t * 14)
        tp.line([(cx - 34, by - h - ext - 4 + lim * 6), (cx + 34, by - h - ext + 6 - lim * 6)], 7, (150, 150, 165))


def manos(tp, w, h, t, ki):
    for i, (tit, sub, col, k, larga) in enumerate((("DERECHA", "uña limada", PINK, "derecha", True),
                                                   ("IZQUIERDA", "uña corta", BLUE, "izquierda", False))):
        kk = pop(t, TT[k] - 0.1, 0.35)
        if kk <= 0:
            continue
        cx = w * (0.27 + 0.46 * i)
        tp.text(cx, 46, tit, "arialblack", 38 * kk, col)
        for j in range(3):
            dedo(tp, cx - 82 + j * 82, h - 70 + (0 if j == 1 else 18), larga,
                 t, smooth(ramp(t, TT[k], 0.6)))
        tp.text(cx, h - 30, sub, "arialblack", 30 * kk, NAVY)


def sonido(tp, w, h, t, ki):
    tp.text(w / 2, 44, "Yema + uña", "arialblack", 40, NAVY)
    for i, (lab, amp, col) in enumerate((("solo yema", 0.45, (150, 150, 170)), ("yema + uña", 1.0, GREEN))):
        y0 = 130 + i * 110
        tp.text(30, y0, lab, "arialblack", 28, NAVY, anchor="lm")
        pts = []
        for j in range(120):
            x = 260 + j * (w - 300) / 119
            pts.append((x, y0 + 34 * amp * math.sin(j / 119 * 10 * math.pi + t * 8)))
        tp.line(pts, 6, col)
    if t > TT["volumen"]:
        tp.text(w / 2, h - 34, "más claro y más fuerte", "arialblack", 32, GREEN)


SPEC = dict(
    num=49,
    gancho=[("¿UÑAS LARGAS", YEL), ("POR DESCUIDO?", WHITE)],
    gancho_hasta="pua",
    error=("Error", 0),
    fondos=[(None, 26), ("derecha", 15), ("izquierda", 29)],
    poses=[("Error", "susto"), ("pua", "festeja"), ("derecha", "explica"), ("yema", "señala_arriba"),
           ("izquierda", "explica"), ("Mandaselo", "señala")],
    toca=[("yema", "izquierda", "criolla")],
    caras=[("Error", "pua", "preocupa"), ("pua", None, "feliz")],
    cards=[
        tarjeta("pua", "yema", "Las uñas son", "SUS PÚAS", PINK, s1=40, s2=56, w=520),
        dict(a="yema", b="izquierda", x=570, y=580, w=620, h=360, ang=-1.5, shadow=GREEN, draw=sonido),
        dict(a="izquierda", b="Mandaselo", x=570, y=580, w=620, h=380, ang=1.5, shadow=BLUE, draw=manos),
        cta_card("Mandaselo", "a ese amigo que", "se muerde las uñas"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt=dict(derecha="derecha", izquierda="izquierda",
                                                                    volumen="volumen"))
