"""357 El que despertaba al sol con el arpa."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=357, nombre='El que despertaba al sol con el arpa', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 68),
           texto='¡A David no lo despertaba el sol: él despertaba al sol! En el salmo cincuenta y siete está escondido en una cueva, porque el rey Saúl lo quiere matar. Y en vez de quejarse, dice: despierten, arpa y lira, ¡haré despertar al nuevo día! ¿A qué hora tocás mejor vos?')


def dibujo(tp, w, h, t, ki):
    u = P.paso(t, TT, "x")
    P.tit(tp, w, "¡BUEN DÍA!" if u > 0.7 else "¡ARRIBA, SOL!", AC)
    tp.rect(24, 84, 456, 300, fill=P.lerp3((60, 70, 120), (176, 224, 250), u))
    if u < 0.6:
        for j in range(9):
            tp.circle(60 + (j * 89) % 380, 100 + (j * 37) % 90, 2 + 1.4 * math.sin(t * 5 + j), fill=P.lerp3((255, 250, 220), (176, 224, 250), u))
    x, y = 334, 292 - 122 * u
    P.rayos(tp, x, y, 58, 58 + 22 * u, 14, (255, 200, 60), t, 7) if u > 0.25 else None
    tp.circle(x, y, 52, fill=(255, 210, 74), outline=TINTA, w=5)
    for s in (-1, 1):
        if u > 0.6:
            tp.circle(x + s * 17, y - 8, 6, fill=TINTA)
        else:
            tp.line([(x + s * 17 - 9, y - 9), (x + s * 17, y - 4), (x + s * 17 + 9, y - 9)], 5, TINTA)
    if u > 0.6:
        tp.line([(x + 18 * math.cos(q), y + 10 + 13 * math.sin(q)) for q in [i * math.pi / 8 for i in range(9)]], 5, TINTA)
    else:
        tp.ellipse(x - 7, y + 10, x + 7, y + 24, fill=TINTA)
        for j in range(3):
            k = (t * 0.6 + j / 3) % 1
            tp.text(x + 52 + 26 * k, y - 62 - 40 * k, "Z", "arialblack", 18 + 12 * k, WHITE)
    if u < 0.75:
        tp.poly([(x - 46, y - 32), (x + 40, y - 38), (x + 64, y - 74), (x - 4, y - 74)], fill=(90, 120, 200), outline=TINTA, w=4)
        tp.circle(x + 66, y - 74, 10, fill=WHITE, outline=TINTA, w=3)
    tp.poly([(24, 356), (24, 268)] + [(24 + i * 14.4, 270 + 10 * math.sin(i * 0.4)) for i in range(31)] + [(456, 356)], fill=(110, 176, 96))
    P.monigote(tp, 104, 346, 1.35, (200, 110, 60), pelo=(130, 66, 26), brazos=(50, 84 + 12 * math.sin(t * 7)), boca=0.4, pant=(200, 110, 60))
    hx, hy = 172, 262
    tp.line([(hx - 22, hy - 58), (hx - 26, hy + 34), (hx + 34, hy + 34), (hx + 26, hy - 20), (hx + 2, hy - 34), (hx - 22, hy - 58)], 9, TINTA)
    tp.line([(hx - 22, hy - 58), (hx - 26, hy + 34), (hx + 34, hy + 34), (hx + 26, hy - 20), (hx + 2, hy - 34), (hx - 22, hy - 58)], 5, (236, 180, 60))
    for k in range(5):
        a = 2.5 * math.sin(t * 40 + k)
        tp.line([(hx - 14 + k * 9, hy - 40 + k * 6), (hx - 14 + k * 9 + a, hy), (hx - 14 + k * 9, hy + 31)], 2, TINTA)
    P.notas(tp, t, 190, 270, 200, 120, 2, WHITE, 0.8)


SPEC = P.spec(
    357, "azul", "folk", ['DAVID NO USABA', 'DESPERTADOR:', 'USABA EL ARPA'], 'En el salmo', 'sol', '¡ARRIBA, SOL!',
    fondos=[(None, 122), ('Y en', 159), ('hare', 106)],
    poses=[(None, 'señala'), ('sol', 'susto'), ('En el salmo', 'explica'), ('Y en', 'explica'), ('hare', 'festeja'), ('A que', 'señala')],
    dibujo=dibujo,
    tarjetas=[('En el salmo', 'Y en', 'ESCONDIDO EN', 'UNA CUEVA'), ('Y en', 'hare', 'DESPIERTEN,', 'ARPA Y LIRA'), ('hare', 'A que', 'SALMO 57:', 'DESPIERTO AL DÍA')],
    preg=('A que', '¿A qué hora', 'tocás mejor?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'hare despertar'})
