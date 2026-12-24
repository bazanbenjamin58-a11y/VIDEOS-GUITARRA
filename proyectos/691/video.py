"""691 El estreno que terminó a los gritos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=691, nombre='El estreno que terminó a los gritos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 72),
           texto='¡El público casi no escuchó la música por sus propios gritos! París, mil novecientos trece: se estrena La consagración de la primavera, de Ígor Stravinski. Ritmos raros, bailarines pisando fuerte… y la gente explotó: risas, insultos y hasta trompadas. Cuentan que Nijinsky, el coreógrafo, gritaba los pasos subido a una silla. Un año después, ¡la ovacionaron! ¿Te animás a escucharla entera?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("r", "u"), 2.3)
    B = (30, 16, 56)
    P.tit(tp, w, ("¡PUM, PUM, PUM!", "¡BUUUU!", "¡BRAVOOO!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def telon(c=(190, 40, 60), c2=(160, 30, 50)):
        for d in (0, 1):
            for i in range(3):
                x0 = 34 + i * 16 if d == 0 else 446 - i * 16
                x1 = x0 + 16 if d == 0 else x0 - 16
                tp.rect(min(x0, x1), 82, max(x0, x1), 360, fill=(c, c2)[i % 2])
        tp.rect(34, 82, 446, 100, fill=c)

    def publico(gesto):
        for f in range(2):
            n = 7 - f
            for i in range(n):
                x = 34 + (i + 0.5 + 0.0 * f) * 412 / n
                y = 300 + f * 30
                m_ = (i * 3 + f * 5) % 7
                e = 17 + f * 3
                c = ((220, 80, 90), (80, 150, 210), (250, 200, 90), (110, 180, 120), (180, 110, 190))[m_ % 5]
                dy = 4 * abs(math.sin(t * 6 + m_))
                if gesto == "bu":
                    a = 12 * math.sin(t * 9 + m_)
                    tp.line([(x + e, y + 20), (x + e + 9, y - 16 + a * 0.5)], 11, B)
                    tp.line([(x + e, y + 20), (x + e + 9, y - 16 + a * 0.5)], 6, c)
                    tp.circle(x + e + 9, y - 20 + a * 0.5, 8, fill=(244, 206, 170), outline=B, w=3)
                else:
                    for d in (-1, 1):
                        tp.line([(x + d * e, y + 20), (x + d * (e + 2), y - 22 - dy)], 11, B)
                        tp.line([(x + d * e, y + 20), (x + d * (e + 2), y - 22 - dy)], 6, c)
                        tp.circle(x + d * (e + 2), y - 26 - dy, 8, fill=(244, 206, 170), outline=B, w=3)
                tp.poly([(x - e - 5, 360), (x - e, y + 14), (x + e, y + 14), (x + e + 5, 360)], fill=c, outline=B, w=4)
                tp.circle(x, y, e, fill=(244, 206, 170), outline=B, w=4)
                tp.poly(P.suave([(x - e, y - 2), (x - e * 0.8, y - e * 0.9), (x, y - e * 1.14), (x + e * 0.8, y - e * 0.9), (x + e, y - 2), (x + e * 0.4, y - e * 0.5), (x - e * 0.4, y - e * 0.5)]), fill=((70, 50, 40), (150, 100, 60), (40, 30, 34))[m_ % 3], outline=B, w=2)
                if gesto == "bu":
                    for d in (-1, 1):
                        tp.line([(x + d * 10, y - 6), (x + d * 3, y - 2)], 3, B)
                tp.ellipse(x - 5, y + 4, x + 5, y + 13, fill=(130, 30, 50), outline=B, w=2)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(250, 200, 120))
        tp.rect(34, 322, 446, 360, fill=(150, 90, 70))
        telon()
        for i, x in enumerate((140, 240, 340)):
            j = abs(math.sin(t * 5 + (0 if i != 1 else 1.57)))
            P.figura(tp, x, 346 - 26 * j, 0.86, ((220, 70, 60), (240, 230, 210), (220, 70, 60))[i], pelo=(90, 50, 30), brazos=(96, 96), codos=(44, 44), boca=0.2, falda="corta", largo=True, borde=B, faja=(60, 110, 150))
            for d in (-1, 1):
                if j < 0.35:
                    tp.line([(x + d * 34, 342), (x + d * 48, 332)], 5, B)
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(90, 60, 120))
        telon()
        P.figura(tp, 150, 262, 0.62, (220, 70, 60), pelo=(90, 50, 30), brazos=(152, 152), codos=(50, 50), boca=-0.8, falda="corta", largo=True, borde=B)
        P.figura(tp, 236, 262, 0.62, (240, 230, 210), pelo=(90, 50, 30), brazos=(152, 152), codos=(50, 50), boca=-0.8, falda="corta", largo=True, borde=B)
        tp.rect(318, 222, 372, 232, fill=(214, 150, 80), outline=B, w=4)
        for x in (324, 366):
            tp.line([(x, 232), (x, 266)], 6, B)
        P.figura(tp, 345, 224, 0.52, (60, 90, 150), pelo=(50, 34, 30), brazos=(120, 120 + 14 * s), codos=(30, 30), boca=1.0, falda=None, largo=False, pant=(40, 50, 90), borde=B)
        n = 1 + int(t * 2.2) % 9
        tp.text(293, 146, "¡%d!" % n, "arialblack", 32, (255, 220, 110))
        publico("bu")
        for i in range(3):
            u = (t * 0.7 + i / 3) % 1
            x = 90 + i * 120 + 50 * u
            y = 300 - 260 * u * (1 - u) * 0.9
            tp.poly(P.suave([(x - 9, y), (x, y - 9), (x + 9, y), (x, y + 9)]), fill=(230, 70, 60), outline=B, w=3)
    else:
        tp.rect(34, 82, 446, 360, fill=(255, 226, 150))
        telon()
        P.figura(tp, 240, 266, 0.8, (50, 50, 70), pelo=(90, 60, 40), brazos=(70, 70), codos=(50, 50), boca=0.9, falda=None, largo=False, pant=(50, 50, 70), lentes=True, borde=B)
        for i in range(6):
            u = (t * 0.5 + i / 6) % 1
            x = 116 + i * 50
            y = 110 + 150 * u
            for a in range(5):
                q = a * 1.257 + t
                tp.circle(x + 6 * math.cos(q), y + 6 * math.sin(q), 5, fill=(240, 90, 120))
            tp.circle(x, y, 4, fill=(255, 220, 90))
        publico("ole")


SPEC = P.spec(
    691, "violeta", "epica", ['LOS GRITOS', 'TAPARON LA', 'ORQUESTA'], 'Paris', 'gritos', '¿¡GRITOS!?',
    fondos=[(None, 91), ('Ritmos', 95), ('Un ano', 91)],
    poses=[(None, 'señala'), ('gritos', 'susto'), ('Paris', 'explica'), ('Ritmos', 'explica'), ('exploto', 'susto'), ('Cuentan que', 'explica'), ('Un ano', 'festeja'), ('Te animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Paris', 'Ritmos', 'STRAVINSKI,', 'PARÍS, 1913'), ('Ritmos', 'Un ano', 'RISAS, INSULTOS', 'Y TROMPADAS'), ('Un ano', 'Te animas', '¡AL AÑO LO', 'OVACIONARON!')],
    preg=('Te animas', '¿Te animás a', 'escucharla entera?'),
    lado='der', transicion='persiana', ambiente='hojas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'r': 'Ritmos', 'u': 'Un año'})
