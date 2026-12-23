"""278 Le cantaron a un pozo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=278, nombre='Le cantaron a un pozo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 62),
           texto='¡Le cantaron a un pozo! El pueblo de Israel cruzaba el desierto, y Dios les prometió agua. Entonces, mientras cavaban, cantaban todos juntos: ¡sube, oh pozo! Era una canción de trabajo, de esas que se cantan para hacer fuerza. Está en Números veintiuno. ¿Qué tema te da fuerza a vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡SUBE, OH POZO!", AC, m=38)
    a = abs(math.sin(t * 2.3))
    ag = (70, 170, 230)
    for i in range(7):
        q = -1 + i / 3
        h_ = (96 - 40 * abs(q)) * (0.55 + 0.45 * a)
        pts = [(246 + q * 74 * v_ / 8, 236 - h_ * math.sin(math.pi * min(1, v_ / 6))) for v_ in range(9)]
        tp.line(pts, 11, ag)
    tp.ellipse(166, 214, 326, 262, fill=(40, 110, 170), outline=TINTA, w=5)
    tp.ellipse(180, 220, 312, 250, fill=ag)
    tp.poly([(166, 238), (326, 238), (316, 340), (176, 340)], fill=(196, 176, 150), outline=TINTA, w=5)
    for j in range(4):
        for i in range(4):
            x = 178 + i * 38 + (j % 2) * 16
            if x + 30 < 318:
                tp.rect(x, 254 + j * 21, x + 32, 270 + j * 21, outline=(140, 118, 92), w=3, r=4)
    for s, x, c in ((-1, 92, (226, 100, 70)), (1, 400, (120, 90, 180))):
        b = 40 * max(0, math.sin(t * 4.6))
        P.monigote(tp, x, 350, 0.95, c, pelo=(40, 26, 20), piel=(206, 150, 110), brazos=(70 + b, 70 + b), boca=0.6 * abs(math.sin(t * 5)))
        f = P.giro(x - s * 38, 268 - b * 0.7, 1, -s * (30 + b))
        tp.line([f(0, 44), f(0, -34)], 7, (120, 78, 46))
        tp.poly([f(-13, -30), f(13, -30), f(10, -58), f(0, -66), f(-10, -58)], fill=(150, 156, 168), outline=TINTA, w=3)
    P.notas(tp, t, 60, 430, 190, 90, 4, COLOR, 0.7)


SPEC = P.spec(
    278, "turquesa", "folk", ['LE CANTARON', 'A UN POZO', 'Y SALIÓ AGUA'], 'pueblo', 'pozo', '¡SUBE, POZO!',
    fondos=[(None, 123), ('cavaban', 94), ('trabajo', 110)],
    poses=[(None, 'señala'), ('pozo', 'susto'), ('pueblo', 'explica'), ('cavaban', 'festeja'), ('trabajo', 'explica'), ('Que tema', 'señala')],
    dibujo=dibujo,
    tarjetas=[('pueblo', 'cavaban', 'EN MEDIO', 'DEL DESIERTO'), ('cavaban', 'trabajo', 'CAVABAN', 'Y CANTABAN'), ('trabajo', 'Que tema', 'NÚMEROS 21:17', '¡SUBE, OH POZO!')],
    preg=('Que tema', '¿Qué tema te', 'da fuerza?'),
    lado='izq', transicion='persiana', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
