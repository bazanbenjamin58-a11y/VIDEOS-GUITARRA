"""95 El plug de tu cable tiene 150 años — fórmula soniko."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE, YEL, NAVY, PINK
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
TT = {}
AZUL = (15, 35, 70)
CYAN = (60, 220, 230)
CYAN_T = (0, 122, 146)   # para textos sobre la tarjeta blanca
TINTA = (20, 30, 50)

CFG = dict(num=95, nombre="El plug de tu cable tiene 150 años", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="El cable de tu guitarra usa una ficha que tiene… ¡casi ciento cincuenta años! Es el plug de un "
                 "cuarto de pulgada, y nació en los conmutadores telefónicos, donde las operadoras conectaban las "
                 "llamadas a mano. Por eso en inglés se llama phone plug. ¿Lo sabías?",
           sub=dict(comun.SUB, hi=CYAN, stroke_col=AZUL, shadow=AZUL))


def plug(tp, w, h, t, ki):
    k = smooth(ramp(t, 0.2, 1.2))
    x = 40 + 120 * k
    y = h / 2 - 20
    tp.line([(0, y), (x, y)], 22, (30, 30, 30))
    tp.rect(x, y - 30, x + 130, y + 30, fill=(60, 60, 65), outline=CYAN, w=3, r=10)
    tp.rect(x + 130, y - 12, x + 250, y + 12, fill=(200, 200, 205), outline=TINTA, w=2, r=4)
    tp.line([(x + 205, y - 12), (x + 205, y + 12)], 4, TINTA)
    tp.circle(x + 262, y, 14, fill=(200, 200, 205), outline=TINTA, w=2)
    tp.rect(w - 90, y - 60, w - 30, y + 60, fill=(40, 40, 45), outline=CYAN, w=3, r=8)
    tp.text(w / 2, 50, "1/4\" = 6,35 MM", "arialblack", 44, CYAN_T)
    tp.text(w / 2, h - 50, "DESDE 1870s", "arialblack", 40, AZUL)


SPEC = dict(
    num=95, acabado=True, musica="pop",
    tema=dict(barra=AZUL, num=CYAN, num_txt=AZUL, gancho_borde=AZUL, card=WHITE, borde=AZUL, tinta=TINTA,
              estilo="pizarra", acento=CYAN_T),
    gancho=[("TU CABLE", WHITE), ("TIENE CASI", CYAN), ("¡150 AÑOS!", WHITE)],
    gancho_hasta="plug",
    error="cincuenta",
    sello=("¡150 AÑOS!", CYAN_T),
    sello_sfx="boom",
    fondos=[(None, 117), ("plug", 111), ("Por", 120)],
    vivo=True, transicion="barrido", ambiente="luces",
    poses=[(None, "señala"), ("cincuenta", "susto"), ("plug", "explica"), ("Por", "explica"), ("sabias", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(plug, "Por", x=705, w=480, h=400, y=1050),
        tarjeta("plug", "Por", "TELÉFONOS", "OPERADORAS A MANO", CYAN_T, s1=52, s2=40, w=580, h=180),
        tarjeta("Por", "sabias", "EN INGLÉS:", "PHONE PLUG", CYAN_T, s1=46, s2=52, w=540, h=180),
        pregunta_card("sabias", "¿Lo sabías?", "Contame abajo"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
