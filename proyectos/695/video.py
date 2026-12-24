"""695 El instrumento que nació en el dos mil."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=695, nombre='El instrumento que nació en el dos mil', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 78),
           texto='¡Parece un instrumento de hace mil años, y lo inventaron en el dos mil! Es el hang. Lo crearon Felix Rohner y Sabina Schärer, en Suiza, a partir de los tambores metálicos del Caribe: dos medias esferas de acero pegadas. ¿Dónde están las notas? En cada abolladura. Y se toca con las manos. En suizo alemán, hang significa mano. ¿Lo escuchaste en la calle?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("d", "m"), 2.3)
    B = (20, 40, 56)
    P.tit(tp, w, ("DOS MITADES", "¡ACÁ ESTÁN!", "SOLO CON LAS MANOS")[k], AC, m=46)
    s = math.sin(t * 2.4)
    A1, A2 = (150, 170, 190), (110, 130, 156)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(206, 230, 240))
        tp.poly([(34, 300), (120, 190), (170, 250), (250, 150), (330, 250), (380, 200), (446, 290), (446, 360), (34, 360)], fill=(150, 186, 206))
        for a, b in ((120, 190), (250, 150), (380, 200)):
            tp.poly([(a, b), (a - 21, b + 27), (a - 6, b + 21), (a + 5, b + 29), (a + 22, b + 27)], fill=WHITE)
        g = 24 * (0.5 + 0.5 * math.cos(t * 2.4))
        x = 240
        tp.poly([(x - 128, 262 + g)] + [(x + 128 * math.cos(q), 262 + g + 60 * math.sin(q)) for q in [math.pi - i * math.pi / 16 for i in range(17)]], fill=A2, outline=B, w=6)
        tp.ellipse(x - 128, 250 + g, x + 128, 276 + g, fill=(90, 106, 130), outline=B, w=6)
        tp.poly([(x + 128 * math.cos(q), 244 - g - 66 * math.sin(q)) for q in [i * math.pi / 16 for i in range(17)]], fill=A1, outline=B, w=6)
        tp.ellipse(x - 24, 176 - g, x + 24, 194 - g, fill=A2, outline=B, w=4)
        for a in (-76, 76):
            tp.ellipse(x + a - 21, 204 - g, x + a + 21, 224 - g, fill=A2, outline=B, w=4)
        for d in (-1, 1):
            y = 253
            tp.poly([(x + d * 156, y - 12 - g * 0.4), (x + d * 156, y + 12 + g * 0.4), (x + d * 140, y)], fill=(255, 190, 60))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(30, 50, 80))
        x, y = 240, 224
        tp.circle(x, y, 132, fill=A1, outline=B, w=8)
        tp.circle(x, y, 122, outline=(190, 206, 220), w=3)
        N = ("LA", "DO", "RE", "MI", "FA", "SOL", "SI")
        n = int(t * 2.6) % 8
        tp.circle(x, y, 31, fill=(255, 206, 90) if n == 7 else A2, outline=B, w=5)
        tp.circle(x, y, 13, fill=A1, outline=B, w=4)
        for i in range(7):
            q = -math.pi / 2 + i * 2 * math.pi / 7
            a, b = x + 84 * math.cos(q), y + 84 * math.sin(q)
            on = i == n
            tp.circle(a, b, 28 + (3 if on else 0), fill=(255, 206, 90) if on else A2, outline=B, w=5)
            tp.text(a, b, N[i], "arialblack", 18, B if on else WHITE)
            if on:
                P.rayos(tp, a, b, 36, 46, 9, (255, 226, 150), t, 4)
        P.notas(tp, t, 48, 96, 126, 330, 3, (255, 206, 90), 0.8)
        P.notas(tp, t + 1, 386, 436, 126, 330, 3, (255, 206, 90), 0.8)
    else:
        tp.rect(34, 82, 446, 360, fill=(250, 220, 180))
        tp.rect(34, 316, 446, 360, fill=(200, 160, 130))
        x = 214
        tp.rect(x - 58, 300, x + 58, 316, fill=(150, 90, 60), outline=B, w=5, r=6)
        for d in (-1, 1):
            tp.line([(x + d * 48, 316), (x + d * 54, 350)], 9, B)
        P.figura(tp, x, 354, 1.0, (230, 100, 80), pelo=(90, 60, 40), brazos=(-30, -30), codos=(-30, -30), boca=0.3, falda=None, largo=False, barba=(90, 60, 40), pant=(70, 90, 130), borde=B)
        for d in (-1, 1):
            pts = [(x + d * 14, 292), (x + d * 48, 300), (x + d * 44, 346)]
            tp.line(pts, 32, B)
            tp.line(pts, 23, (70, 90, 130))
            tp.ellipse(x + d * 48 - 17, 338, x + d * 48 + 17, 354, fill=(60, 50, 60), outline=B, w=4)
        y = 250
        tp.ellipse(x - 88, y - 8, x + 88, y + 48, fill=A2, outline=B, w=5)
        tp.poly([(x + 88 * math.cos(q), y + 19 - 46 * math.sin(q)) for q in [i * math.pi / 16 for i in range(17)]] + [(x - 88, y + 19), (x + 88, y + 19)], fill=A1, outline=B, w=5)
        tp.ellipse(x - 17, y - 25, x + 17, y - 11, fill=A2, outline=B, w=4)
        for a in (-52, 52):
            tp.ellipse(x + a - 15, y - 7, x + a + 15, y + 8, fill=A2, outline=B, w=4)
        for d in (-1, 1):
            h = 17 * abs(math.sin(t * 5 + (0 if d > 0 else 1.57)))
            pts = [(x + d * 34, 222), (x + d * 84, 236), (x + d * 54, y - 10 - h)]
            tp.line(pts, 28, B)
            tp.line(pts, 19, (230, 100, 80))
            tp.circle(pts[-1][0], pts[-1][1], 12, fill=(244, 206, 170), outline=B, w=4)
            if h < 5:
                P.rayos(tp, x + d * 54, y - 8, 17, 27, 8, (20, 130, 180), t, 4)
        P.notas(tp, t, 330, 430, 126, 300, 5, (20, 120, 170), 1.0)


SPEC = P.spec(
    695, "cian", "lofi", ['PARECE MUY', 'ANTIGUO, ¡Y ES', 'DEL 2000!'], 'Es el hang', 'dos mil', '¿¡DEL 2000!?',
    fondos=[(None, 126), ('Lo crearon', 109), ('Y se toca', 98)],
    poses=[(None, 'señala'), ('dos mil', 'susto'), ('Es el hang', 'explica'), ('Lo crearon', 'explica'), ('Donde estan', 'explica'), ('abolladura', 'susto'), ('Y se toca', 'festeja'), ('Lo escuchaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Es el hang', 'Donde estan', 'NACIÓ EN SUIZA,', 'AÑO 2000'), ('Donde estan', 'Y se toca', 'CADA ABOLLADURA,', 'UNA NOTA'), ('Y se toca', 'Lo escuchaste', 'HANG QUIERE', 'DECIR «MANO»')],
    preg=('Lo escuchaste', '¿Lo escuchaste', 'en la calle?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'d': 'Dónde están', 'm': 'Y se toca'})
