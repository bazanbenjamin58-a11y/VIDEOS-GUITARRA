"""360 El buen oído de Moisés."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=360, nombre='El buen oído de Moisés', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 74),
           texto='¡Josué escuchó un canto, y creyó que era una guerra! Bajaba del monte con Moisés, y sentía gritos en el campamento. Pero Moisés tenía mejor oído. Le dijo: no son gritos de victoria, ni de derrota. Lo que escucho es gente cantando. ¡Y así era! ¿Alguna vez escuchaste cualquier cosa?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¿QUÉ SE ESCUCHA?", AC, m=37)
    tp.poly([(44, 356), (44, 236), (92, 176), (150, 206), (226, 300), (300, 356)], fill=(170, 130, 96), outline=TINTA, w=4)
    tp.poly([(92, 176), (150, 206), (186, 250), (120, 236)], fill=(196, 158, 122))
    P.monigote(tp, 96, 214, 0.98, (80, 120, 180), pelo=(236, 236, 236), brazos=(40, 70), pant=(80, 120, 180))
    P.monigote(tp, 172, 262, 0.98, (190, 80, 60), pelo=(40, 28, 22), brazos=(150, 150), boca=0.5, pant=(190, 80, 60))
    for i, x in enumerate((330, 402)):
        tp.poly([(x - 34, 352), (x, 296), (x + 34, 352)], fill=((240, 214, 160), (226, 190, 130))[i], outline=TINTA, w=4)
        tp.poly([(x - 9, 352), (x, 326), (x + 9, 352)], fill=TINTA)
    P.notas(tp, t, 316, 430, 286, 210, 4, AC, 0.7)
    k = P.fase(t, TT, ("x",), 1.3)
    if k == 0:
        tp.rect(214, 92, 366, 160, fill=WHITE, outline=TINTA, w=4, r=18)
        tp.poly([(226, 156), (250, 156), (208, 182)], fill=WHITE)
        tp.line([(226, 159), (208, 182), (250, 159)], 4, TINTA)
        for s in (-1, 1):
            tp.line([(290 - s * 26, 146), (290 + s * 24, 106)], 7, (120, 126, 146))
            tp.line([(290 - s * 26 - 9, 136 - 0), (290 - s * 12, 148)], 6, (150, 96, 40))
    else:
        tp.rect(150, 92, 302, 160, fill=WHITE, outline=TINTA, w=4, r=18)
        tp.poly([(162, 156), (186, 156), (134, 172)], fill=WHITE)
        tp.line([(162, 159), (134, 172), (186, 159)], 4, TINTA)
        for j in range(3):
            P.nota(tp, 188 + j * 40, 144 + 4 * math.sin(t * 6 + j), 0.68, AC)


SPEC = P.spec(
    360, "rojo", "folk", ['CONFUNDIÓ UN', 'CANTO CON UNA', 'GUERRA'], 'Bajaba', 'guerra', '¿GUERRA?',
    fondos=[(None, 79), ('Pero Moises', 123), ('Lo que', 124)],
    poses=[(None, 'señala'), ('guerra', 'susto'), ('Bajaba', 'explica'), ('Pero Moises', 'explica'), ('Y asi', 'festeja'), ('Alguna', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Bajaba', 'Pero Moises', 'JOSUÉ: ¡HAY', 'GUERRA ABAJO!'), ('Pero Moises', 'Lo que', 'NI VICTORIA,', 'NI DERROTA'), ('Lo que', 'Alguna', 'ES GENTE', 'CANTANDO')],
    preg=('Alguna', '¿Alguna vez', 'escuchaste mal?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'gente cantando'})
