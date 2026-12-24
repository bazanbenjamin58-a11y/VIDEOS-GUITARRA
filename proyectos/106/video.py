"""106 La guitarra no tenía seis cuerdas — historia, fórmula soniko."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
TT = {}
SEPIA = (80, 50, 30)
OCRE = (240, 170, 60)
TINTA = (70, 45, 25)

CFG = dict(num=106, nombre="La guitarra no tenía seis cuerdas", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Hace trescientos años, la guitarra… ¡no tenía seis cuerdas! La guitarra barroca tenía cinco órdenes, "
                 "casi todos de cuerdas dobles. Recién a fines del mil setecientos aparecieron las de seis cuerdas "
                 "simples, como la tuya. ¿Te imaginás tocar con cinco?",
           sub=dict(comun.SUB, hi=OCRE, stroke_col=SEPIA, shadow=SEPIA))


def clavijero(tp, cx, top, n, doble, lab, k, w_):
    tp.rect(cx - 80, top, cx + 80, top + 200, fill=(180, 120, 70), outline=TINTA, w=3, r=14)
    for i in range(n):
        y = top + 30 + i * (140 / max(n - 1, 1))
        tp.circle(cx - 95, y, 10, fill=(230, 220, 190), outline=TINTA, w=2)
    m = int(k * n + 0.999)
    for i in range(m):
        x = cx - 55 + i * (110 / max(n - 1, 1))
        if doble:
            tp.line([(x - 5, top + 15), (x - 5, top + 300)], 3, WHITE)
            tp.line([(x + 5, top + 15), (x + 5, top + 300)], 3, WHITE)
        else:
            tp.line([(x, top + 15), (x, top + 300)], 5, WHITE)
    tp.text(cx, top - 28, lab, "arialblack", 30, TINTA)


def cuerdas(tp, w, h, t, ki):
    k = smooth(ramp(t, 0.2, 1.0))
    clavijero(tp, w * 0.27, 50, 5, True, "BARROCA", k, w)
    k2 = smooth(ramp(t, 1.0, 1.8))
    clavijero(tp, w * 0.73, 50, 6, False, "MODERNA", k2, w)
    tp.text(w * 0.27, h - 28, "5 DOBLES", "arialblack", 28, (200, 60, 40))
    if t > 1.8:
        tp.text(w * 0.73, h - 28, "6 SIMPLES", "arialblack", 28, (200, 60, 40))


SPEC = dict(
    num=106, acabado=True, musica="blues",
    tema=dict(barra=SEPIA, num=OCRE, num_txt=SEPIA, gancho_borde=SEPIA, card=(250, 242, 225), borde=SEPIA,
              tinta=TINTA, estilo="cuaderno", acento=(200, 60, 40)),
    gancho=[("HACE 300 AÑOS", WHITE), ("LA GUITARRA NO", OCRE), ("TENÍA 6 CUERDAS", WHITE)],
    gancho_hasta="barroca",
    error="tenia",
    sello=("¡TENÍA 5!", (200, 60, 40)),
    sello_sfx="boom",
    fondos=[(None, 132), ("barroca", 108), ("recien", 80)],
    vivo=True, transicion="circulo", ambiente="luces",
    poses=[(None, "señala"), ("tenia", "susto"), ("barroca", "explica"), ("recien", "explica"),
           ("imaginas", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(cuerdas, "recien", x=705, w=480, h=380, y=1050),
        tarjeta("barroca", "recien", "5 ÓRDENES", "CASI TODOS DOBLES", (200, 60, 40), s1=52, s2=42, w=580, h=180),
        tarjeta("recien", "imaginas", "6 CUERDAS SIMPLES:", "FINES DEL 1700", (200, 60, 40), s1=42, s2=46, w=600, h=180),
        pregunta_card("imaginas", "¿Te imaginás", "tocar con 5?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
