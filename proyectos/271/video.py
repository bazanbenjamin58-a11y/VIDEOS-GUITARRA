"""271 La batalla que se ganó con trompetas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=271, nombre='La batalla que se ganó con trompetas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 64),
           texto='¡Ganó una batalla con trompetas! Gedeón tenía apenas trescientos hombres contra un ejército enorme. De noche rodearon el campamento, tocaron todos juntos, y rompieron cántaros con antorchas adentro. El enemigo se asustó tanto que salió corriendo. Está en Jueces siete. ¿La conocías?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡A LA CUENTA DE TRES!", TINTA)
    k = (t * 0.55) % 1.5
    rot = k > 0.62
    x, y = 336, 244
    if rot:
        P.rayos(tp, x, y - 14, 74, 104 + 8 * math.sin(t * 14), 16, (240, 150, 40), t, 7)
        z = min(1, (k - 0.62) * 5)
        for i, (a, b, g) in enumerate(((-62, -44, 20), (64, -36, -30), (-70, 36, 60), (72, 42, 10), (-26, 78, 100), (30, 84, 40))):
            f = P.giro(x + a * z, y + b * z + 26 * z * z, 0.8, g + 90 * z)
            tp.poly([f(-20, -14), f(16, -18), f(22, 10), f(-8, 18)], fill=(190, 106, 62), outline=TINTA, w=4)
        tp.line([(x, y + 86), (x, y + 10)], 15, (110, 68, 38))
        g = 8 * math.sin(t * 13)
        tp.poly([(x - 28, y + 14), (x - 34, y - 20), (x - 12 + g, y - 78), (x + 4, y - 40), (x + 18 + g, y - 64), (x + 34, y - 16), (x + 26, y + 14)], fill=(246, 140, 34), outline=TINTA, w=4)
        tp.poly([(x - 13, y + 12), (x - 15, y - 12), (x + g * 0.5, y - 42), (x + 15, y - 10), (x + 12, y + 12)], fill=(255, 226, 110))
    else:
        s = 1.5 * math.sin(t * 40) * (k > 0.45)
        tp.poly([(x - 24 + s, y - 84), (x + 24 + s, y - 84), (x + 20 + s, y - 58), (x + 56 + s, y - 14), (x + 50 + s, y + 48), (x + 24 + s, y + 88), (x - 24 + s, y + 88), (x - 50 + s, y + 48), (x - 56 + s, y - 14), (x - 20 + s, y - 58)], fill=(196, 112, 66), outline=TINTA, w=5)
        tp.rect(x - 30 + s, y - 94, x + 30 + s, y - 80, fill=(214, 134, 84), outline=TINTA, w=4, r=5)
        tp.line([(x - 48 + s, y - 8), (x - 24 + s, y + 4), (x + s, y - 8), (x + 24 + s, y + 4), (x + 48 + s, y - 8)], 5, (120, 60, 34))
        if k > 0.4:
            tp.line([(x + 6, y - 70), (x - 8, y - 30), (x + 10, y - 4), (x - 6, y + 40)], 4, (255, 210, 110))
    for j in range(3):
        a = 2 * math.sin(t * 18 + j)
        P.trompeta(tp, 96 + j * 24, 130 + j * 76 + a, 0.62, (240, 186, 70), TINTA, -12 + 4 * math.sin(t * 5 + j))


SPEC = P.spec(
    271, "lacre", "epica", ['GANÓ UNA', 'BATALLA CON', 'TROMPETAS'], 'Gedeon', 'trompetas', '¡CON TROMPETAS!',
    fondos=[(None, 124), ('rompieron', 112), ('Jueces', 107)],
    poses=[(None, 'señala'), ('trompetas', 'susto'), ('Gedeon', 'explica'), ('rompieron', 'festeja'), ('enemigo', 'susto'), ('Jueces', 'explica'), ('conocias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Gedeon', 'rodearon', '300 HOMBRES CONTRA', 'UN EJÉRCITO'), ('rodearon', 'enemigo', 'TROMPETAS, CÁNTAROS', 'Y ANTORCHAS'), ('enemigo', 'conocias', 'JUECES 7:', 'SALIERON CORRIENDO')],
    preg=('conocias', '¿La', 'conocías?'),
    lado='der', transicion='barrido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
