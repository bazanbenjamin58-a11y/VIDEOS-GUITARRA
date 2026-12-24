"""339 La novia que corrigió a Spinetta."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=339, nombre='La novia que corrigió a Spinetta', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 62),
           texto='¡La novia de Spinetta le corrigió la letra de Muchacha ojos de papel! Él tenía diecinueve años, y la escribió para ella: Cristina Bustamante. Cuando se la cantó, ella le dijo que una parte sonaba a catálogo de ropa interior. ¡Y la cambiaron entre los dos! ¿A quién le mostrás tus temas primero?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "OJOS DE PAPEL", AC)
    papel, som = (250, 244, 228), (214, 200, 178)
    b = 1 if (t * 0.7) % 1 < 0.9 else 0.12
    cx, cy = 134, 216
    tp.poly([(cx - 78, 352), (cx - 92, 250), (cx - 80, 150), (cx - 40, 102), (cx, 92), (cx + 40, 102), (cx + 80, 150), (cx + 92, 250), (cx + 78, 352)], fill=(120, 64, 60), outline=(255, 160, 240), w=4)
    tp.ellipse(cx - 56, cy - 76, cx + 56, cy + 76, fill=(238, 196, 164), outline=(60, 34, 40), w=4)
    tp.poly([(cx - 60, cy - 24), (cx - 48, cy - 74), (cx, cy - 92), (cx + 48, cy - 74), (cx + 60, cy - 24), (cx + 22, cy - 52), (cx - 6, cy - 46)], fill=(120, 64, 60))
    for s in (-1, 1):
        x = cx + s * 25
        tp.poly([(x - 21, cy), (x - 8, cy - 14 * b - 2), (x + 8, cy - 14 * b - 2), (x + 21, cy), (x + 8, cy + 14 * b + 2), (x - 8, cy + 14 * b + 2)], fill=papel, outline=som, w=3)
        if b > 0.5:
            tp.circle(x + 5 * math.sin(t * 1.4), cy, 8, fill=(90, 60, 170))
            tp.circle(x + 5 * math.sin(t * 1.4) + 3, cy - 3, 2.6, fill=WHITE)
        for k in (-1, 0, 1):
            tp.line([(x + k * 9, cy - 14 * b - 3), (x + k * 13, cy - 24 * b - 5)], 3, papel)
    tp.poly([(cx - 5, cy + 22), (cx + 7, cy + 22), (cx + 1, cy + 10)], fill=(222, 170, 140))
    tp.ellipse(cx - 15, cy + 38, cx + 15, cy + 50, fill=(210, 80, 90))
    tp.rect(258, 104, 442, 336, fill=papel, outline=som, w=4, r=5)
    k = P.paso(t, TT, "x", dur=1.2)
    for i in range(6):
        y = 132 + i * 34
        tp.line([(276, y), (276 + (146 - (i * 37) % 50), y)], 7, (170, 160, 176))
    y = 132 + 2 * 34
    tp.line([(270, y + 5), (270 + 158 * k, y - 5)], 7, (226, 50, 70))
    px, py = 270 + 158 * k, y - 5
    tp.poly([(px, py), (px + 9, py - 22), (px + 22, py - 10)], fill=(240, 210, 160), outline=(60, 34, 40), w=2)
    tp.poly([(px + 9, py - 22), (px + 38, py - 56), (px + 53, py - 43), (px + 22, py - 10)], fill=(255, 190, 60), outline=(60, 34, 40), w=3)
    if k > 0.9:
        P.corazon(tp, 408, 310, 14 + 2 * math.sin(t * 6), (226, 50, 70))


SPEC = P.spec(
    339, "violeta", "vals", ['LA NOVIA LE', 'CORRIGIÓ LA', 'LETRA A SPINETTA'], 'El tenia', 'corrigio', '¡CORREGIDA!',
    fondos=[(None, 120), ('Cuando', 115), ('la cambiaron', 114)],
    poses=[(None, 'señala'), ('corrigio', 'susto'), ('El tenia', 'explica'), ('Cuando', 'susto'), ('la cambiaron', 'festeja'), ('A quien', 'señala')],
    dibujo=dibujo,
    tarjetas=[('El tenia', 'Cuando', '19 AÑOS Y', 'ENAMORADO'), ('Cuando', 'la cambiaron', '¿CATÁLOGO DE', 'ROPA INTERIOR?'), ('la cambiaron', 'A quien', 'QUEDÓ UN CLÁSICO', 'DEL ROCK NACIONAL')],
    preg=('A quien', '¿A quién le mostrás', 'tus temas?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'la cambiaron'})
