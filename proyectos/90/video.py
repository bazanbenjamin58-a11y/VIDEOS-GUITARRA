"""90 Las perillas de tono de la Strato — fórmula soniko ("tu guitarra…" + giro), voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE, YEL, NAVY, PINK
from formato36 import tarjeta, pregunta_card, heroe
TT = {}
AZUL = (20, 40, 90)
CELESTE = (90, 200, 255)
ROJO = (240, 50, 60)
CREMA = (245, 236, 210)
TINTA = (25, 30, 45)

CFG = dict(num=90, nombre="Las perillas de tono de tu Strato", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Tu Strato tiene dos perillas de tono… ¡y ninguna le toca la pastilla del puente! En la Strato "
                 "clásica, una va a la del mástil y la otra a la del medio. Así la diseñó Leo Fender en el cincuenta "
                 "y cuatro. ¿Vos las usás o las dejás en diez?",
           sub=dict(comun.SUB, hi=CELESTE, stroke_col=AZUL, shadow=AZUL))


def perillas(tp, w, h, t, ki):
    # golpeador con 3 pastillas (izq) y 3 perillas (der)
    tp.rect(20, 20, w - 20, h - 20, fill=CREMA, outline=TINTA, w=3, r=30)
    nombres = ("MÁSTIL", "MEDIO", "PUENTE")
    ys = (95, 185, 285)
    for i, y in enumerate(ys):
        tp.rect(50, y - 22, 230, y + 22, fill=WHITE, outline=TINTA, w=3, r=20)
        for k in range(6):
            tp.circle(78 + k * 29, y, 6, fill=(150, 150, 150))
        tp.text(140, y + 42, nombres[i], "arialblack", 22, TINTA)
    perillas_ = (("VOL", 95), ("TONO", 185), ("TONO", 275))
    for j, (lab, y) in enumerate(perillas_):
        a = math.radians(-90 + 40 * math.sin(t * 3 + j))
        tp.circle(w - 95, y, 36, fill=WHITE, outline=TINTA, w=3)
        tp.line([(w - 95, y), (w - 95 + 26 * math.cos(a), y + 26 * math.sin(a))], 5, TINTA)
        tp.text(w - 95, y + 50, lab, "arialblack", 20, TINTA)
    k = smooth(ramp(t, 0.3, 1.5))
    # flechas tono 1 -> mástil, tono 2 -> medio
    for (yk, yp) in ((185, 95), (275, 185)):
        x0, x1 = w - 135, 245
        xm = x0 + (x1 - x0) * k
        ym = yk + (yp - yk) * k
        tp.line([(x0, yk), (xm, ym)], 6, CELESTE)
        if k > 0.95:
            tp.circle(x1, yp, 9, fill=CELESTE)
    # puente tachado
    if t > 1.6:
        p = 1 + 0.12 * math.sin(t * 10)
        tp.line([(60, 263 - 30 * p), (220, 307 + 30 * p)], 9, ROJO)
        tp.line([(60, 307 + 30 * p), (220, 263 - 30 * p)], 9, ROJO)


SPEC = dict(
    num=90, acabado=True, musica="rock",
    tema=dict(barra=AZUL, num=CELESTE, num_txt=AZUL, gancho_borde=AZUL, card=WHITE, borde=AZUL, tinta=TINTA,
              estilo="blanca", acento=CELESTE),
    gancho=[("TU STRATO TIENE", WHITE), ("2 PERILLAS DE TONO", CELESTE), ("¿Y EL PUENTE?", WHITE)],
    gancho_hasta="clasica",
    error="ninguna",
    sello=("¡NINGUNA!", ROJO),
    sello_sfx="boom",
    fondos=[(None, 56), ("clasica", 44), ("Leo", 18)],
    poses=[(None, "señala"), ("ninguna", "susto"), ("clasica", "explica"), ("Leo", "explica"), ("usas", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(perillas, "Leo", x=705, w=480, h=400, y=1050),
        tarjeta("clasica", "Leo", "TONO 1 → MÁSTIL", "TONO 2 → MEDIO", ROJO, s1=44, s2=44, w=600, h=180),
        tarjeta("Leo", "usas", "LEO FENDER", "STRATOCASTER, 1954", ROJO, s1=50, s2=38, w=580, h=180),
        pregunta_card("usas", "¿Las usás o", "las dejás en 10?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
