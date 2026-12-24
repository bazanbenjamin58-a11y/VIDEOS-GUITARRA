"""489 La noche que Cosquín conoció a Mercedes Sosa."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=489, nombre='La noche que Cosquín conoció a Mercedes Sosa', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 62),
           texto='¡No la querían dejar cantar, y la plaza se vino abajo! Cosquín, mil novecientos sesenta y cinco. La comisión no quería, pero Jorge Cafrune la llamó igual, desde el escenario. Subió sola, con un bombo. ¡Y la ovacionaron! Era Mercedes Sosa. ¿Qué canción de ella te gusta?')


def dibujo(tp, w, h, t, ki):
    o = P.paso(t, TT, "x", dur=0.6)
    P.tit(tp, w, "SOLA CON EL BOMBO", (150, 40, 30), m=36)
    B = (52, 26, 22)
    tp.rect(40, 82, 440, 360, fill=(38, 34, 74))
    for i in range(14):
        k = 0.5 + 0.5 * math.sin(t * 3 + i * 1.7)
        tp.circle(56 + (i * 83) % 372, 92 + (i * 37) % 60, 1.6 + 1.6 * k, fill=(250, 240, 200))
    tp.poly([(150, 82), (330, 82), (376, 306), (104, 306)], fill=(96, 78, 110))
    tp.poly([(186, 82), (294, 82), (330, 306), (150, 306)], fill=(170, 140, 130))
    tp.rect(40, 300, 440, 318, fill=(150, 92, 52), outline=B, w=4)
    x, y = 226, 300
    # poncho y pelo largo
    tp.poly(P.suave([(x - 24, y - 168), (x, y - 180), (x + 24, y - 168), (x + 34, y - 110), (x + 30, y - 84), (x - 30, y - 84), (x - 34, y - 110)]), fill=(28, 22, 28), outline=B, w=4)
    tp.poly([(x - 20, y - 118), (x + 20, y - 118), (x + 74, y - 34), (x + 52, y - 4), (x - 52, y - 4), (x - 74, y - 34)], fill=(200, 50, 50), outline=B, w=5)
    for i, c in enumerate(((250, 214, 90), (40, 30, 34), (250, 240, 220))):
        a = 20 + i * 9
        tp.line([(x - 26 - i * 14, y - 104 + a * 1.25), (x, y - 84 + a * 1.4), (x + 26 + i * 14, y - 104 + a * 1.25)], 6, c)
    tp.circle(x, y - 140, 25, fill=(206, 150, 112), outline=B, w=4)
    tp.poly(P.suave([(x - 27, y - 134), (x - 24, y - 162), (x, y - 170), (x + 24, y - 162), (x + 27, y - 134), (x + 14, y - 154), (x - 14, y - 154)]), fill=(28, 22, 28))
    for s in (-1, 1):
        tp.arc(x + s * 9, y - 140, 5, 200, 340, 3, B)
    bo = 0.4 + 0.6 * abs(math.sin(t * 5))
    tp.ellipse(x - 7, y - 128 - 1, x + 7, y - 128 + 9 * bo, fill=(130, 30, 40), outline=B, w=2)
    # bombo
    g = abs(math.sin(t * 5.2))
    bx, by = x + 66, y - 46
    tp.rect(bx - 34, by - 34, bx + 34, by + 40, fill=(214, 170, 110), outline=B, w=5, r=8)
    for i in range(4):
        tp.line([(bx - 30 + i * 17, by - 30), (bx - 21 + i * 17, by + 36)], 3, (150, 96, 50))
    tp.ellipse(bx - 38, by - 46, bx + 38, by - 20, fill=(250, 238, 214), outline=B, w=5)
    tp.line([(x + 46, y - 92), (bx + 4, by - 62 - 26 * g), (bx + 8, by - 38 - 20 * g)], 7, (150, 96, 50))
    tp.circle(bx + 8, by - 38 - 20 * g, 9, fill=(250, 238, 214), outline=B, w=3)
    if g < 0.25:
        tp.arc(bx, by - 34, 52, 200, 340, 4, (255, 226, 150))
    # público: brazos arriba cuando la ovacionan
    for i in range(11):
        px = 56 + i * 37
        py = 350 + 6 * (i % 2)
        a = (30 + 16 * abs(math.sin(t * 7 + i))) * o
        for s in (-1, 1):
            tp.line([(px + s * 12, py), (px + s * 15, py - a)], 6, (24, 20, 34)) if a > 3 else None
        tp.circle(px, py - 12, 13, fill=(24, 20, 34))
        tp.rect(px - 17, py - 2, px + 17, 360, fill=(24, 20, 34), r=6)
    P.notas(tp, t, 70, 150, 240, 112, 3, (255, 214, 120), 0.8)
    if o > 0.5:
        tp.text(384, 132, "¡BRAVO!", "arialblack", 22, (255, 226, 130))


SPEC = P.spec(
    489, "lacre", "folk", ['NO LA DEJABAN', 'CANTAR… Y FUE', 'UNA OVACIÓN'], 'Cosquin', 'dejar', '¡QUE CANTE!',
    fondos=[(None, 103), ('Cafrune', 93), ('ovacionaron', 138)],
    poses=[(None, 'señala'), ('dejar', 'susto'), ('Cosquin', 'explica'), ('Cafrune', 'explica'), ('ovacionaron', 'festeja'), ('cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Cosquin', 'Cafrune', 'COSQUÍN,', '31 DE ENERO DE 1965'), ('Cafrune', 'ovacionaron', 'CAFRUNE LA LLAMÓ', 'AL ESCENARIO'), ('ovacionaron', 'cancion', 'MERCEDES SOSA,', 'UNA VOZ Y UN BOMBO')],
    preg=('cancion', '¿Qué canción', 'de ella te gusta?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'ovacionaron'})
