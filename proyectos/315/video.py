"""315 El instrumento que se toca de a dos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=315, nombre='El instrumento que se toca de a dos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 62),
           texto='¡Este instrumento no se puede tocar solo! El siku de los Andes viene en dos mitades: ira y arca. Cada músico tiene la mitad de las notas, y la melodía salta de uno al otro, como una charla. Si falta tu compañero, ¡no hay canción! ¿Con quién lo tocarías vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "IRA Y ARCA", AC, m=40)
    v = t * 2.6
    n = int(v)
    f = v - n
    sec = (0, 1, 2, 3, 4, 3, 2, 1, 4, 5, 3, 1)
    caña, osc = (226, 184, 112), (150, 104, 52)

    def tubo(lado, i):
        if lado == 0:
            return 70 + i * 25
        return 286 + i * 25

    def largo(i):
        return 168 - i * 19
    for lado in (0, 1):
        for i in range(6 if lado == 0 else 7):
            x, L = tubo(lado, i), largo(i + (0.5 if lado else 0))
            on = n % 2 == lado and sec[(n // 2) % 12] == i
            tp.rect(x - 11, 162, x + 11, 162 + L, fill=(255, 150, 70) if on else caña, outline=TINTA, w=3, r=9)
            tp.ellipse(x - 11, 154, x + 11, 170, fill=osc, outline=TINTA, w=3)
        a, b = tubo(lado, 0) - 15, tubo(lado, 5 if lado == 0 else 6) + 15
        for y in (190, 206):
            tp.rect(a, y, b, y + 9, fill=(200, 50, 70) if y == 190 else AC, outline=TINTA, w=2)

    def boca(k):
        return tubo(k % 2, sec[(k // 2) % 12])
    xa, xb = boca(n), boca(n + 1)
    u = smooth(f)
    x, y = xa + (xb - xa) * u, 146 - 50 * math.sin(math.pi * u)
    tp.circle(x, y, 13, fill=(255, 92, 60), outline=TINTA, w=4)
    for d in (1, 2, 3):
        g = max(0, u - 0.09 * d)
        tp.circle(xa + (xb - xa) * g, 146 - 50 * math.sin(math.pi * g), 9 - 2 * d, fill=(255, 170, 130))


SPEC = P.spec(
    315, "turquesa", "folk", ['ESTE INSTRUMENTO', 'NO SE PUEDE', 'TOCAR SOLO'], 'El siku', 'solo', '¡DE A DOS!',
    fondos=[(None, 79), ('Cada', 133), ('Si falta', 124)],
    poses=[(None, 'señala'), ('solo', 'susto'), ('El siku', 'explica'), ('Cada', 'explica'), ('Si falta', 'susto'), ('Con quien', 'señala')],
    dibujo=dibujo,
    tarjetas=[('El siku', 'Cada', 'DOS MITADES:', 'IRA Y ARCA'), ('Cada', 'Si falta', 'CADA UNO TIENE', 'LA MITAD'), ('Si falta', 'Con quien', 'SIN COMPAÑERO', 'NO HAY CANCIÓN')],
    preg=('Con quien', '¿Con quién', 'lo tocarías?'),
    lado='der', transicion='fundido', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
