"""51 La guitarra sartén — sección "Historia en 20 segundos", música blues, tarjetas de cuaderno."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, cta_card
TT = {}
MARRON = (70, 38, 18)
TINTA = (70, 40, 20)
AMBAR = (245, 170, 60)
TEJA = (210, 90, 40)
METAL = (196, 198, 206)
METAL_D = (120, 122, 135)

CFG = dict(num=51, nombre="La guitarra sartén", voz="Charon", rate="+8%", max_voz=24.5, max_dur=26.5,
           tail=1.2,
           texto="Año 1931. Una de las primeras guitarras eléctricas tenía forma de sartén. Beauchamp y Rickenbacker "
                 "crearon la Frying Pan: una guitarra hawaiana que se tocaba acostada. Su micrófono magnético fue de "
                 "los primeros. ¿Y el apodo? Por su forma: cuerpo redondo y mango largo. Mandáselo a ese amigo que "
                 "cocina mejor de lo que toca.",
           sub=dict(comun.SUB, hi=(255, 180, 60), stroke_col=(60, 30, 12), shadow=(60, 30, 12)))


def sarten(tp, cx, cy, r, largo, cuerdas=True, k=1.0):
    """la Frying Pan vista de arriba: cuerpo redondo y mango largo"""
    tp.rect(cx + r * 0.7, cy - r * 0.2, cx + r * 0.7 + largo, cy + r * 0.2, fill=(120, 72, 38), outline=MARRON, w=4,
            r=r * 0.1)
    for i in range(1, 7):
        x = cx + r * 0.7 + largo * i / 7
        tp.line([(x, cy - r * 0.2), (x, cy + r * 0.2)], 2, (230, 210, 170))
    tp.circle(cx, cy, r, fill=METAL, outline=MARRON, w=5)
    tp.circle(cx, cy, r * 0.8, outline=METAL_D, w=3)
    if cuerdas:
        tp.rect(cx - r * 0.55, cy - r * 0.32, cx - r * 0.35, cy + r * 0.32, fill=MARRON, r=4)
        for j in range(6):
            y = cy - r * 0.15 + j * r * 0.06
            tp.line([(cx - r * 0.45, y), (cx - r * 0.45 + (r * 1.15 + largo) * k, y)], 2, (90, 90, 100))


def acostada(tp, w, h, t, ki):
    tp.text(w / 2, 50, "SE TOCABA ACOSTADA", "arialblack", 40, TINTA)
    cx, cy = 190, h / 2 + 30
    sarten(tp, cx, cy, 100, 300)
    k = smooth(ramp(t, TT["acostada"], 0.4))
    if k > 0:
        x = cx + 60 + 120 * (0.5 + 0.5 * math.sin(t * 3.2))
        tp.rect(x - 16, cy - 40, x + 16, cy + 40, fill=(200, 205, 215), outline=TINTA, w=3, r=10)
        tp.text(x, cy - 62, "slide", "arialblack", 28 * k, TEJA)


def microfono(tp, w, h, t, ki):
    tp.text(w / 2, 50, "MICRÓFONO MAGNÉTICO", "arialblack", 40, TINTA)
    cx, cy = 170, h / 2 + 30
    # imán de herradura
    tp.arc(cx, cy, 70, 180, 360, 34, (220, 50, 50))
    tp.rect(cx - 87, cy, cx - 53, cy + 70, fill=(220, 50, 50))
    tp.rect(cx + 53, cy, cx + 87, cy + 70, fill=(220, 50, 50))
    tp.rect(cx - 87, cy + 50, cx - 53, cy + 70, fill=METAL)
    tp.rect(cx + 53, cy + 50, cx + 87, cy + 70, fill=METAL)
    for j in range(6):
        y = cy + 4 + j * 9
        tp.line([(cx - 120, y), (cx + 120, y + 2 * math.sin(t * 30 + j))], 2, (60, 60, 70))
    for i in range(3):
        f = ((t * 1.2 + i / 3) % 1)
        rr = 30 + f * 70
        tp.arc(cx + 110, cy + 30, rr, -40, 40, 5, TEJA + (int(255 * (1 - f)),))
    tp.text(w - 40, cy - 10, "de los", "arialblack", 34, TINTA, anchor="rm")
    tp.text(w - 40, cy + 36, "PRIMEROS", "arialblack", 40, TEJA, anchor="rm")


def apodo(tp, w, h, t, ki):
    tp.text(w / 2, 50, "¿POR QUÉ “SARTÉN”?", "arialblack", 40, TINTA)
    cy = h / 2 + 20
    # sartén de cocina
    tp.rect(140, cy - 12, 225, cy + 12, fill=(40, 40, 45), r=10)
    tp.circle(95, cy, 66, fill=(55, 55, 60), outline=(25, 25, 28), w=5)
    tp.circle(95, cy, 48, fill=(80, 80, 86))
    tp.text(275, cy - 6, "=", "arialblack", 64, TEJA)
    sarten(tp, 400, cy, 62, 120)
    kk = pop(t, TT["redondo"] - 0.1, 0.3)
    if kk > 0:
        tp.text(450, h - 40, "cuerpo redondo", "arialblack", 26 * kk, TINTA)
    kk = pop(t, TT["mango"] - 0.1, 0.3)
    if kk > 0:
        tp.text(130, h - 40, "mango largo", "arialblack", 26 * kk, TEJA)


SPEC = dict(
    acabado=True,
    num=51,
    musica="blues",
    tema=dict(barra=(95, 52, 25), num=AMBAR, num_txt=MARRON, gancho_borde=MARRON, card=(252, 243, 220), borde=MARRON,
              tinta=TINTA, estilo="cuaderno", acento=TEJA),
    gancho=[("AÑO 1931", AMBAR), ("¿UNA GUITARRA", WHITE), ("SARTÉN?", TEJA)],
    gancho_hasta="Beauchamp",
    error=None,
    fondos=[(None, 111), ("hawaiana", 92), ("apodo", 102)],
    vivo=True, transicion="barrido", ambiente="notas",
    poses=[("sarten", "brazos_arriba"), ("Beauchamp", "explica"), ("acostada", "señala_arriba"), ("microfono", "explica"),
           ("apodo", "encoge"), ("forma", "explica"), ("Mandaselo", "señala")],
    toca=[(None, "sarten", "electrica")],
    caras=[("sarten", None, "feliz")],
    cards=[
        tarjeta("Beauchamp", "hawaiana", "Beauchamp y Rickenbacker", "LA “FRYING PAN”", TEJA, s1=32, s2=52, w=600,
                h=180),
        dict(a="hawaiana", b="microfono", x=570, y=600, w=620, h=340, ang=-1.5, shadow=TEJA, draw=acostada),
        dict(a="microfono", b="apodo", x=570, y=600, w=620, h=320, ang=1.5, shadow=TEJA, draw=microfono),
        dict(a="apodo", b="Mandaselo", x=570, y=600, w=620, h=320, ang=-1.5, shadow=TEJA, draw=apodo),
        cta_card("Mandaselo", "a ese amigo que cocina", "mejor de lo que toca"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt=dict(acostada="acostada", redondo="redondo",
                                                                    mango="mango"))
