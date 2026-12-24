"""310 Piaf le prestó su escenario."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=310, nombre='Piaf le prestó su escenario', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 70),
           texto='¡Édith Piaf le prestó su escenario a un guitarrista argentino! Era mil novecientos cincuenta, en París. Atahualpa Yupanqui recién llegaba, y casi nadie lo conocía. Piaf lo escuchó tocar, y lo invitó a su propio recital. ¡Y Europa lo descubrió! ¿Cuál es tu tema preferido de él?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "PARÍS, 1950", AC)
    oro = (255, 206, 110)
    x = 122
    tp.poly([(x - 62, 354), (x - 40, 270), (x - 16, 176), (x - 4, 96), (x + 4, 96), (x + 16, 176), (x + 40, 270), (x + 62, 354), (x + 34, 354), (x + 22, 312), (x, 300), (x - 22, 312), (x - 34, 354)], fill=(120, 84, 120), outline=oro, w=4)
    for y, a in ((270, 46), (300, 54), (178, 21)):
        tp.rect(x - a, y - 6, x + a, y + 6, fill=oro, r=3)
    for y0, y1, a0, a1 in ((188, 226, 15, 24), (226, 264, 24, 37)):
        tp.line([(x - a0, y0), (x + a1, y1)], 3, oro)
        tp.line([(x + a0, y0), (x - a1, y1)], 3, oro)
    for j in range(16):
        k = 0.5 + 0.5 * math.sin(t * 9 + j * 2.7)
        y = 110 + j * 15
        a = 4 + (y - 96) * (0.13 if y < 180 else 0.2)
        tp.circle(x + a * (1 if j % 2 else -1), y, 1.5 + 4 * k, fill=(255, 246, 214))
    tp.poly([(330, 82), (362, 82), (444, 350), (248, 350)], fill=(74, 58, 96))
    tp.ellipse(246, 334, 446, 364, fill=(108, 88, 130))
    guitar(tp, 346, 278, 0.38, 3 + 5 * math.sin(t * 2.4), "criolla")
    P.notas(tp, t, 244, 300, 300, 110, 3, AC, 0.8)


SPEC = P.spec(
    310, "violeta", "vals", ['LA GRAN PIAF', 'LE PRESTÓ SU', 'ESCENARIO'], 'Atahualpa', 'argentino', '¡A UN ARGENTINO!',
    fondos=[(None, 142), ('Piaf lo', 91), ('Europa', 97)],
    poses=[(None, 'señala'), ('argentino', 'susto'), ('Atahualpa', 'explica'), ('Piaf lo', 'explica'), ('Europa', 'festeja'), ('Cual', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Atahualpa', 'Piaf lo', 'ATAHUALPA YUPANQUI,', 'PARÍS, 1950'), ('Piaf lo', 'Europa', 'PIAF LO ESCUCHÓ', 'Y LO INVITÓ'), ('Europa', 'Cual', 'DE ARGENTINA', 'A TODA EUROPA')],
    preg=('Cual', '¿Tu tema preferido', 'de Yupanqui?'),
    lado='izq', transicion='fundido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
