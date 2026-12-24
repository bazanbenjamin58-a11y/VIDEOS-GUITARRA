"""682 El cantante que curó a un rey."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=682, nombre='El cantante que curó a un rey', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 76),
           texto='¡El rey estaba tan triste que le recetaron un cantante! Felipe Quinto de España no quería ni levantarse. En mil setecientos treinta y siete, la reina llamó a Farinelli, la voz más famosa de Europa. Cuentan que le cantó las mismas arias todas las noches, ¡durante casi diez años! Y que el rey, de a poco, mejoró. ¿Qué canción te levanta a vos?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("f", "m"), 2.3)
    B = (30, 16, 56)
    P.tit(tp, w, ("ME QUEDO EN LA CAMA", "¡LAAAAA!", "¡ARRIBA, MAJESTAD!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def cama(x0, triste):
        tp.rect(x0, 160, x0 + 22, 344, fill=(150, 100, 50), outline=B, w=5)
        tp.poly([(x0 + 4, 162), (x0 + 11, 142), (x0 + 18, 162)], fill=(255, 206, 70), outline=B, w=3)
        tp.rect(x0 + 18, 272, x0 + 222, 336, fill=(246, 240, 250), outline=B, w=5)
        tp.poly([(x0 + 84, 268), (x0 + 222, 268), (x0 + 222, 336), (x0 + 94, 336)], fill=(120, 50, 150), outline=B, w=5)
        for i in range(3):
            tp.circle(x0 + 122 + i * 36, 302, 7, fill=(255, 206, 70))
        tp.rect(x0 + 24, 236, x0 + 92, 280, fill=WHITE, outline=B, w=4, r=12)
        x, y = x0 + 66, 236
        tp.circle(x, y, 32, fill=(244, 206, 170), outline=B, w=5)
        for d in (-1, 1):
            for j in range(3):
                tp.circle(x + d * 33, y - 8 + j * 15, 10, fill=(214, 206, 200), outline=B, w=3)
        tp.poly([(x - 28, y - 24), (x - 34, y - 58), (x - 15, y - 42), (x, y - 64), (x + 15, y - 42), (x + 34, y - 58), (x + 28, y - 24)], fill=(255, 206, 70), outline=B, w=5)
        for d in (-1, 1):
            tp.circle(x + d * 11, y - 3, 3.6, fill=B)
        if triste:
            tp.arc(x, y + 20, 10, 200, 340, 4, B)
            for d in (-1, 1):
                tp.line([(x + d * 17, y - 11), (x + d * 6, y - 16)], 4, B)
            q = (t * 0.7) % 1
            tp.ellipse(x + 11 - 3, y + 4 + 18 * q, x + 11 + 4, y + 13 + 18 * q, fill=(90, 160, 230))
        else:
            tp.arc(x, y + 8, 10, 20, 160, 4, B)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(90, 80, 130))
        tp.rect(34, 336, 446, 360, fill=(70, 50, 80))
        tp.rect(318, 116, 414, 246, fill=(60, 70, 110), outline=(190, 150, 80), w=7)
        tp.line([(366, 118), (366, 244)], 5, (190, 150, 80))
        for i in range(9):
            u = (t * 1.3 + i * 0.37) % 1
            x = 326 + (i * 29) % 82
            tp.line([(x, 124 + 104 * u), (x - 3, 136 + 104 * u)], 3, (150, 190, 240))
        cama(60, True)
        for a, b, r in ((190, 128, 18), (214, 118, 24), (240, 128, 18)):
            tp.circle(a, b + 2 * s, r + 3, fill=B)
        for a, b, r in ((190, 128, 18), (214, 118, 24), (240, 128, 18)):
            tp.circle(a, b + 2 * s, r, fill=(150, 156, 180))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(70, 50, 110))
        tp.poly([(262, 82), (330, 82), (420, 340), (200, 340)], fill=(100, 74, 150))
        tp.rect(34, 336, 446, 360, fill=(60, 36, 70))
        x = 306
        P.figura(tp, x, 352, 1.08, (220, 60, 90), pelo=(240, 236, 230), brazos=(74, 74), codos=(40, 40), boca=1.0, falda=None, largo=True, pant=(246, 236, 210), faja=(255, 206, 70), borde=B)
        y = 352 - 198 * 1.08
        for i, c in enumerate(((255, 206, 70), (90, 200, 220), (240, 110, 160))):
            z = P.giro(x + (i - 1) * 13, y + 10, 1, (i - 1) * 24 + 4 * s)
            tp.poly(P.suave([z(0, 0), z(9, -14), z(6, -34), z(0, -44), z(-6, -34), z(-9, -14)]), fill=c, outline=B, w=3)
        P.notas(tp, t, 54, 214, 126, 250, 6, (255, 206, 90), 1.0)
        for i in range(3):
            u = (t * 0.9 + i / 3) % 1
            tp.arc(x - 24, 352 - 168, 40 + 60 * u, 150, 210, 5, (255, 226, 170))
        n = int(P.tramo(t, TT, "f", 3.0, 3.4) * 3000)
        tp.rect(48, 288, 200, 332, fill=WHITE, outline=B, w=5, r=9)
        tp.text(124, 310, "NOCHE %d" % max(1, n), "arialblack", 21, (120, 40, 140))
    else:
        tp.rect(34, 82, 446, 360, fill=(255, 226, 170))
        tp.rect(34, 336, 446, 360, fill=(200, 150, 100))
        tp.rect(290, 104, 414, 252, fill=(150, 214, 250), outline=(190, 150, 80), w=7)
        tp.circle(352, 172, 29, fill=(255, 220, 90))
        P.rayos(tp, 352, 172, 37, 52, 12, (255, 220, 90), t)
        P.figura(tp, 160, 354, 1.0, (120, 50, 150), pelo=(214, 206, 200), brazos=(130 + 8 * s, 130 - 8 * s), codos=(24, 24), boca=1.0, falda="larga", largo=True, borde=B)
        x, y = 160, 354 - 190
        tp.poly([(x - 28, y - 2), (x - 34, y - 36), (x - 15, y - 20), (x, y - 42), (x + 15, y - 20), (x + 34, y - 36), (x + 28, y - 2)], fill=(255, 206, 70), outline=B, w=5)
        P.notas(tp, t, 240, 420, 276, 330, 4, (190, 50, 140), 0.9)


SPEC = P.spec(
    682, "violeta", "vals", ['AL REY LE', 'RECETARON UN', 'CANTANTE'], 'Felipe', 'tan triste', '¿¡UN CANTANTE!?',
    fondos=[(None, 162), ('la reina', 91), ('Y que el rey', 90)],
    poses=[(None, 'señala'), ('tan triste', 'susto'), ('Felipe', 'explica'), ('la reina', 'explica'), ('Cuentan que', 'explica'), ('diez anos', 'susto'), ('Y que el rey', 'festeja'), ('Que cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Felipe', 'la reina', 'FELIPE V,', 'REY DE ESPAÑA'), ('la reina', 'Y que el rey', 'FARINELLI CANTABA', 'TODAS LAS NOCHES'), ('Y que el rey', 'Que cancion', 'CASI DIEZ', 'AÑOS SEGUIDOS')],
    preg=('Que cancion', '¿Qué canción te', 'levanta a vos?'),
    lado='der', transicion='fundido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'f': 'la reina llam', 'm': 'Y que el rey'})
