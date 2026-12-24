"""395 La guitarra millonaria olvidada en un tren."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=395, nombre='La guitarra millonaria olvidada en un tren', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 66),
           texto='¡Se olvidó en un tren la guitarra de los dos mil millones de dólares! Es la de Nile Rodgers. Con ella grabó éxitos de Chic, Bowie y Madonna, y esa música vendió una fortuna. Avisó a los trenes… ¡y a las pocas horas apareció! ¿Vos qué te olvidaste viajando?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡CHAU, GUITARRA!", AC)
    B = (24, 20, 36)
    tp.rect(28, 78, 452, 362, fill=(255, 176, 120))
    tp.rect(28, 78, 452, 112, fill=(255, 150, 124))
    s = t * 130
    for i in range(5):
        x = 28 + (i * 104 - s * 0.35) % 520 - 48
        if 60 < x < 420:
            tp.poly([(x - 32, 176), (x - 32, 112), (x - 8, 112), (x - 8, 96), (x + 14, 96), (x + 14, 126), (x + 32, 126), (x + 32, 176)], fill=(214, 116, 122))
    tp.rect(28, 262, 452, 300, fill=(92, 78, 104))
    y0 = 1.6 * math.sin(t * 17)
    tp.rect(28, 124 + y0, 452, 262 + y0, fill=(216, 222, 234))
    tp.rect(28, 124 + y0, 452, 138 + y0, fill=(160, 168, 188))
    tp.rect(28, 226 + y0, 452, 240 + y0, fill=(214, 52, 110))
    for x in (34, 316, 392):
        tp.rect(x, 150 + y0, x + 58, 214 + y0, fill=(78, 104, 150), outline=B, w=4, r=8)
        tp.line([(x + 12, 204 + y0), (x + 34, 160 + y0)], 6, (120, 150, 196))
    tp.rect(108, 146 + y0, 300, 218 + y0, fill=(255, 232, 168), outline=B, w=5, r=10)
    guitar(tp, 152, 184 + y0, 0.25, 84, "crema")
    for i in range(6):
        x = 54 + i * 74
        tp.circle(x, 268, 19, fill=(52, 50, 66), outline=B, w=3)
        q = t * 9
        tp.line([(x - 13 * math.cos(q), 268 - 13 * math.sin(q)), (x + 13 * math.cos(q), 268 + 13 * math.sin(q))], 4, (190, 196, 210))
    tp.rect(28, 296, 452, 362, fill=(176, 162, 178))
    tp.rect(28, 296, 452, 304, fill=(255, 214, 90))
    a = 150 + 22 * math.sin(t * 9)
    P.monigote(tp, 372, 358, 0.86, (40, 160, 170), pelo=(30, 24, 30), piel=(150, 98, 66), brazos=(a, 330 - a), boca=0.9)
    for d in (-1, 1):
        tp.line([(372 + d * 34, 246), (372 + d * 46, 232)], 5, B)
    for j in range(3):
        u = (t * 1.6 + j / 3) % 1
        tp.line([(300 - 230 * u, 318 + j * 15), (262 - 230 * u if 262 - 230 * u > 30 else 30, 318 + j * 15)], 5, P.lerp3(WHITE, (176, 162, 178), u))


SPEC = P.spec(
    395, "violeta", "pop", ['DEJÓ EN EL TREN', 'LA GUITARRA DE', '2.000 MILLONES'], 'Nile', 'tren', '¡EN EL TREN!',
    fondos=[(None, 97), ('Bowie', 100), ('Aviso', 134)],
    poses=[(None, 'señala'), ('tren', 'susto'), ('Nile', 'explica'), ('Bowie', 'festeja'), ('Aviso', 'explica'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Nile', 'Bowie', 'NILE RODGERS', 'Y SU STRATOCASTER'), ('Bowie', 'Aviso', 'ESA MÚSICA VENDIÓ', '2.000 MILLONES'), ('Aviso', 'Vos', 'EN POCAS HORAS', '¡APARECIÓ!')],
    preg=('Vos', '¿Qué te', 'olvidaste vos?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
