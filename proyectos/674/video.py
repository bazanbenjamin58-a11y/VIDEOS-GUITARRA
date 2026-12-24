"""674 El triángulo no está roto."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=674, nombre='El triángulo no está roto', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 74),
           texto='¡El triángulo no está roto: esa punta abierta es a propósito! Si lo cerrás del todo, da una nota fija. Con la punta abierta salen un montón de sonidos juntos, y no se distingue ninguna nota. ¡Por eso combina con cualquier canción! Liszt lo usó tanto en un concierto, que un crítico lo llamó concierto para triángulo. ¿Lo tocaste en la escuela?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "l"), 2.3)
    B = (10, 34, 56)
    P.tit(tp, w, ("¿Y ESE AGUJERO?", "¡MIL SONIDOS JUNTOS!", "¡TIN, TIN, TIN!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def tri(x, y, e, a, g=5.0, ab=True, c=(214, 222, 236)):
        z = P.giro(x, y, e, a)
        L = [z(-66, 58), z(0, -62), z(70, 58), z(-44 if ab else -66, 58)]
        tp.line(L, (g + 5) * e * 2, B)
        for q in (L[0], L[-1]):
            tp.circle(*q, (g + 5) * e, fill=B)
        for q in L[1:3]:
            tp.circle(*q, (g + 5) * e, fill=B)
        tp.line(L, g * e * 2, c)
        for q in L:
            tp.circle(*q, g * e, fill=c)
        return z
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(40, 70, 120))
        v_ = 2.4 * math.sin(t * 34) * max(0, math.cos(t * 2.2))
        x, y = 226, 236
        tp.line([(x + v_, y - 62), (x, 116)], 4, (255, 206, 90))
        tp.line([(x + 44, 101), (x + 4, 113)], 32, B)
        tp.line([(x + 44, 101), (x + 4, 113)], 23, (244, 206, 170))
        z = tri(x, y, 1.1, v_, 5.4)
        q = z(-55, 58)
        tp.circle(*q, 30, outline=(255, 90, 90), w=6)
        tp.line([(66, 196), (q[0] - 34, q[1] - 34)], 8, (255, 90, 90))
        tp.poly([(q[0] - 20, q[1] - 24), (q[0] - 46, q[1] - 26), (q[0] - 26, q[1] - 48)], fill=(255, 90, 90))
        tp.text(96, 176, "¿ACÁ?", "arialblack", 25, WHITE)
        u = max(0, math.cos(t * 2.2 + 0.4))
        zz = P.giro(376 - 40 * u, 250, 1, -52)
        tp.line([zz(0, -40), zz(0, 60)], 13, B)
        tp.line([zz(0, -40), zz(0, 60)], 6, (190, 200, 220))
        P.notas(tp, t, 330, 426, 126, 196, 3, (120, 230, 255), 0.9)
    elif k == 1:
        for i, (y0, c) in enumerate(((82, (226, 236, 246)), (223, (255, 236, 190)))):
            tp.rect(34, y0, 446, y0 + 137, fill=c)
        tri(108, 158, 0.66, 0, 6, False, (170, 180, 200))
        tri(108, 298, 0.66, 1.6 * math.sin(t * 30), 6, True, (170, 180, 200))
        P.onda(tp, 186, 426, 140, 17, t, (40, 100, 190), 7, 0.06, 0)
        tp.text(306, 194, "UNA NOTA FIJA", "arialblack", 22, B)
        for i, (c, f, a) in enumerate((((220, 60, 60), 0.05, 20), ((240, 150, 30), 0.09, 16), ((40, 150, 90), 0.14, 14), ((60, 90, 210), 0.21, 12), ((160, 60, 190), 0.30, 9))):
            P.onda(tp, 186, 426, 270 + (i - 2) * 4, a, t * (1 + 0.3 * i) + i, c, 4, f, 0)
        tp.text(306, 332, "¡TODAS A LA VEZ!", "arialblack", 21, B)
        tp.line([(34, 221), (446, 221)], 5, WHITE)
    else:
        tp.rect(34, 82, 446, 360, fill=(110, 50, 60))
        tp.rect(34, 322, 446, 360, fill=(80, 36, 44))
        tp.poly([(44, 322), (44, 236), (64, 224), (196, 224), (196, 246), (214, 246), (214, 262), (176, 262), (176, 322)], fill=(30, 26, 34), outline=B, w=5)
        tp.rect(150, 246, 212, 254, fill=WHITE, outline=B, w=2)
        P.figura(tp, 246, 352, 0.86, (40, 40, 56), pelo=(224, 206, 170), brazos=(62, 24), codos=(-20, 20), boca=-0.4, falda=None, largo=True, pant=(40, 40, 56), borde=B)
        z = tri(182, 172, 1.02, 3 * math.sin(t * 4), 7, True, (255, 220, 110))
        P.figura(tp, 376, 352, 0.98, (90, 70, 60), pelo=(110, 100, 96), barba=(110, 100, 96), brazos=(74, 26), codos=(96, 30), boca=1.0, falda=None, largo=False, pant=(70, 56, 60), lentes=True, borde=B)
        tp.text(376, 118 + 3 * s, "¡JA, JA!", "arialblack", 25, WHITE)


SPEC = P.spec(
    674, "cian", "vals", ['EL TRIÁNGULO', 'NO ESTÁ ROTO:', 'ES A PROPÓSITO'], 'Si lo cerras', 'no esta roto', '¿¡A PROPÓSITO!?',
    fondos=[(None, 91), ('Con la punta', 111), ('Liszt', 90)],
    poses=[(None, 'señala'), ('no esta roto', 'susto'), ('Si lo cerras', 'explica'), ('Con la punta', 'explica'), ('Por eso', 'festeja'), ('Liszt', 'explica'), ('un critico', 'susto'), ('Lo tocaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Si lo cerras', 'Con la punta', 'CERRADO:', 'UNA NOTA FIJA'), ('Con la punta', 'Liszt', 'ABIERTO: MIL', 'SONIDOS JUNTOS'), ('Liszt', 'Lo tocaste', '¡CONCIERTO PARA', 'TRIÁNGULO!')],
    preg=('Lo tocaste', '¿Lo tocaste', 'en la escuela?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'Con la punta', 'l': 'Liszt lo'})
