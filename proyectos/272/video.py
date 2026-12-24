"""272 El recital arriba de la muralla."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=272, nombre='El recital arriba de la muralla', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 62),
           texto='¡Este recital fue arriba de una muralla! Cuando terminaron de reconstruir los muros de Jerusalén, Nehemías armó dos coros enormes, y los mandó a caminar por encima, uno para cada lado, con arpas y címbalos. Se juntaron en el templo, ¡y la alegría se oía desde lejos! ¿Dónde tocarías vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "NEHEMÍAS 12", AC)
    k = (t * 0.2) % 1
    pz, pb = (232, 196, 140), (186, 140, 88)
    for i in range(10):
        tp.rect(24 + i * 44, 232, 48 + i * 44, 256, fill=pz, outline=TINTA, w=4)
    tp.rect(22, 254, 458, 360, fill=pz, outline=TINTA, w=5)
    for j in range(4):
        for i in range(8):
            x = 26 + i * 56 + (j % 2) * 28
            if x + 50 < 456:
                tp.rect(x, 262 + j * 24, x + 50, 282 + j * 24, outline=pb, w=3, r=3)
    tp.rect(196, 288, 284, 360, fill=(110, 70, 40), outline=TINTA, w=5, r=30)
    tp.rect(196, 326, 284, 360, fill=(110, 70, 40))
    ro = ((226, 80, 70), (60, 140, 210), (250, 190, 60), (110, 180, 100), (170, 100, 190))
    for s in (-1, 1):
        for i in range(5):
            d = 40 + i * 38 + 60 * (1 - k) - 34 * k
            x = 240 + s * d
            if 30 < x < 450 and d > 16:
                b = 5 * abs(math.sin(t * 7 + i))
                P.monigote(tp, x, 236 - b, 0.58, ro[(i + (s > 0) * 2) % 5], pelo=((40, 26, 20), (90, 58, 34), (24, 18, 16))[i % 3], brazos=(120, 150) if i % 2 else (70, 60), boca=0.6 * abs(math.sin(t * 6 + i)))
    P.notas(tp, t, 60, 430, 140, 84, 4, AC, 0.6)


SPEC = P.spec(
    272, "naranja", "epica", ['UN RECITAL', 'ARRIBA DE UNA', 'MURALLA'], 'terminaron', 'muralla', '¡ALLÁ ARRIBA!',
    fondos=[(None, 112), ('coros', 164), ('templo', 153)],
    poses=[(None, 'señala'), ('muralla', 'susto'), ('terminaron', 'explica'), ('coros', 'explica'), ('templo', 'festeja'), ('Donde', 'señala')],
    dibujo=dibujo,
    tarjetas=[('terminaron', 'coros', 'NEHEMÍAS TERMINÓ', 'LOS MUROS'), ('coros', 'templo', 'DOS COROS, UNO', 'PARA CADA LADO'), ('templo', 'Donde', 'NEHEMÍAS 12:43:', 'SE OÍA DESDE LEJOS')],
    preg=('Donde', '¿Dónde', 'tocarías vos?'),
    lado='izq', transicion='circulo', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
