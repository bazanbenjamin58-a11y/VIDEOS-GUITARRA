"""100 El alma de tu eléctrica es de metal — guitarra, fórmula soniko."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
TT = {}
GRAFITO = (34, 38, 48)
ACERO = (150, 200, 230)
NARANJA = (255, 140, 40)
MADERA = (190, 130, 70)
TINTA = (25, 30, 40)

CFG = dict(num=100, nombre="El alma de tu eléctrica", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Tu eléctrica tiene un alma… ¡y es de metal! Adentro del mástil hay una varilla de acero que se "
                 "llama alma. Aguanta la tensión de las cuerdas para que el mástil no se doble. Y con una llavecita "
                 "la ajustás. ¿Vos sabías que la tenía?",
           sub=dict(comun.SUB, hi=NARANJA, stroke_col=GRAFITO, shadow=GRAFITO))


def alma(tp, w, h, t, ki):
    # mástil visto de costado con la varilla adentro
    y0, y1 = 120, 230
    tp.rect(30, y0, w - 30, y1, fill=MADERA, outline=TINTA, w=3, r=14)
    for k in range(1, 9):
        x = 30 + k * (w - 60) / 9
        tp.line([(x, y0), (x, y0 + 14)], 4, (220, 220, 220))
    k = smooth(ramp(t, 0.2, 1.2))
    xr = 50 + (w - 100) * k
    tp.rect(50, 165, xr, 185, fill=ACERO, outline=TINTA, w=2, r=8)
    tp.text(w / 2, 75, "VARILLA DE ACERO", "arialblack", 34, TINTA)
    # llave allen girando en la punta
    if t > 1.2:
        a = t * 4
        cx, cy = w - 60, 175
        tp.line([(cx, cy), (cx + 60 * math.cos(a), cy + 60 * math.sin(a))], 10, NARANJA)
        tp.circle(cx, cy, 10, fill=TINTA)
    tp.text(w / 2, h - 70, "EL ALMA", "arialblack", 46, NARANJA)


SPEC = dict(
    num=100, acabado=True, musica="rock",
    tema=dict(barra=GRAFITO, num=NARANJA, num_txt=GRAFITO, gancho_borde=GRAFITO, card=WHITE, borde=GRAFITO,
              tinta=TINTA, estilo="blanca", acento=NARANJA),
    gancho=[("TU ELÉCTRICA", WHITE), ("TIENE UN ALMA", NARANJA), ("¡Y ES DE METAL!", WHITE)],
    gancho_hasta="adentro",
    error="metal",
    sello=("¡DE ACERO!", NARANJA),
    sello_sfx="boom",
    fondos=[(None, 88), ("adentro", 80), ("aguanta", 111)],
    vivo=True, transicion="persiana", ambiente="notas",
    poses=[(None, "señala"), ("metal", "susto"), ("adentro", "explica"), ("aguanta", "explica"),
           ("llavecita", "festeja"), ("sabias", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(alma, "aguanta", x=705, w=480, h=380, y=1050),
        tarjeta("aguanta", "llavecita", "AGUANTA LA TENSIÓN", "DE LAS CUERDAS", NARANJA, s1=42, s2=44, w=600, h=180),
        tarjeta("llavecita", "sabias", "SE AJUSTA", "CON UNA LLAVE", NARANJA, s1=50, s2=44, w=560, h=180),
        pregunta_card("sabias", "¿Sabías que", "la tenía?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
