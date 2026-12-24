"""647 La guitarra hecha con fósforos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=647, nombre='La guitarra hecha con fósforos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 72),
           texto='¡Esta guitarra está hecha con fósforos usados! Jack Hall era un marinero inglés, y en los viajes largos juntaba los fósforos de toda la tripulación. Primero armó un violín: ¡más de dieciocho mil, pegados uno por uno! Después, la guitarra, un banjo y mandolinas. Estuvieron guardados décadas. ¿Y suenan? ¡Suenan de verdad! Hasta los tocó Yehudi Menuhin. ¿Vos tendrías tanta paciencia?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "q"), 2.3)
    B = (64, 36, 24)
    P.tit(tp, w, ("¿TE QUEDA ALGUNO?", "UNO POR UNO…", "¡SUENA!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def fosf(x, y, a, l=44, usado=True):
        z = P.giro(x, y, 1, a)
        tp.line([z(0, 0), z(0, -l)], 6, B)
        tp.line([z(0, 0), z(0, -l)], 3, (246, 214, 150))
        tp.circle(*z(0, -l), 5, fill=(50, 40, 40) if usado else (220, 50, 40), outline=B, w=2)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(170, 220, 240))
        o = 6 * math.sin(t * 1.4)
        tp.rect(28, 268 + o * 0.5, 452, 360, fill=(60, 130, 190))
        tp.rect(28, 318, 452, 360, fill=(180, 120, 76), outline=B, w=4)
        for i in range(8):
            tp.line([(60 + i * 54, 320), (60 + i * 54, 358)], 3, (140, 90, 56))
        for y in (258, 288):
            tp.line([(28, y), (452, y)], 6, (240, 240, 244))
        for i in range(5):
            tp.line([(58 + i * 92, 256), (58 + i * 92, 318)], 6, (240, 240, 244))
        P.figura(tp, 134, 352, 1.08, (240, 244, 250), pelo=(130, 84, 50), brazos=(30, 66), codos=(20, 20), boca=0.8, falda=None, largo=False, pant=(40, 60, 110), borde=B)
        yy = 352 - 200 * 1.08
        tp.poly([(110, 352 - 146 * 1.08), (158, 352 - 146 * 1.08), (134, 352 - 116 * 1.08)], fill=(40, 60, 110), outline=B, w=3)
        tp.ellipse(134 - 32, yy - 4, 134 + 32, yy + 14, fill=(250, 250, 252), outline=B, w=4)
        tp.poly([(134 - 22, yy + 2), (134 - 18, yy - 17), (134 + 18, yy - 17), (134 + 22, yy + 2)], fill=(250, 250, 252), outline=B, w=4)
        P.figura(tp, 372, 352, 1.04, (40, 60, 110), pelo=(60, 40, 34), barba=(60, 40, 34), brazos=(66, 26), codos=(10, 10), boca=0.5, falda=None, largo=False, pant=(50, 50, 70), borde=B)
        tp.rect(222, 176, 288, 216, fill=(230, 70, 50), outline=B, w=4, r=3)
        tp.rect(230, 182, 280, 200, fill=(255, 226, 140))
        for i in range(5):
            fosf(236 + i * 10, 178, -8 + i * 4, 26)
        for i in range(4):
            u = (t * 0.4 + i / 4) % 1
            fosf(290 - 100 * u + 10, 170 - 50 * math.sin(math.pi * u) + 40 * u, 40 + 200 * u, 28)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(120, 76, 50))
        n = P.tramo(t, TT, "p", 3.2, 3.6)
        z = P.giro(214, 226, 1, 90)
        L = []
        for i in range(23):
            x = -66 + i * 6
            L.append((x, 40 - math.sqrt(max(0, 68 ** 2 - x * x)), 40 + math.sqrt(max(0, 68 ** 2 - x * x))))
        for i in range(19):
            x = -54 + i * 6
            L.append((x, -56 - math.sqrt(max(0, 56 ** 2 - x * x)), -56 + math.sqrt(max(0, 56 ** 2 - x * x))))
        for i in range(13):
            x = -36 + i * 6
            L.append((x, -34, 6))
        for px_, py_, r in ((0, 40, 73), (0, -56, 61)):
            tp.circle(*z(px_, py_), r, fill=B)
        tp.poly([z(-42, -40), z(42, -40), z(42, 10), z(-42, 10)], fill=B)
        for i, (x, y0, y1) in enumerate(L):
            if n * 1.2 > i / len(L):
                tp.line([z(x, y0), z(x, y1)], 4.4, ((250, 214, 146), (240, 196, 124))[i % 2])
        for d in (-1, 1):
            tp.line([z(d * 25, -30), z(d * 21, -22), z(d * 27, -6), z(d * 33, 10), z(d * 28, 17)], 5, (50, 30, 24))
        for i in range(5):
            if n * 1.2 > 0.8 + i * 0.05:
                tp.line([z(-10 + i * 5, -108), z(-10 + i * 5, -186)], 4.4, ((250, 214, 146), (240, 196, 124))[i % 2])
        if n * 1.2 > 1:
            tp.poly([z(-9, -20), z(9, -20), z(7, -170), z(-7, -170)], fill=(60, 36, 28))
            tp.poly([z(-13, 60), z(13, 60), z(8, 104), z(-8, 104)], fill=(60, 36, 28))
            tp.poly([z(-24, 22), z(24, 22), z(20, 28), z(-20, 28)], fill=(200, 60, 40), outline=B, w=2)
            for i in range(4):
                tp.line([z(-7 + i * 4.6, -184), z(-10 + i * 6.6, 62)], 1.6, (250, 244, 225))
            tp.circle(*z(0, -194), 10, fill=(200, 60, 40), outline=B, w=3)
        for i in range(9):
            fosf(76 + i * 41, 352 - (i % 3) * 5, -60 + (i * 47) % 120, 38)
        tp.text(110, 112, ("%d" % int(18000 * min(1, n * 1.2))), "arialblack", 36, (255, 226, 140))
    else:
        tp.rect(28, 82, 452, 360, fill=(110, 30, 44))
        tp.poly([(200, 82), (280, 82), (356, 356), (124, 356)], fill=(150, 54, 62))
        tp.ellipse(110, 326, 370, 364, fill=(190, 96, 80))
        P.figura(tp, 232, 350, 1.14, (40, 40, 50), pelo=(214, 210, 204), brazos=(20, 20), codos=(20, 20), boca=0.6, falda=None, largo=False, pant=(40, 40, 50), guita="criolla", borde=B)
        T_ = P.giro(232 + 4 * 1.14, 350 - 88 * 1.14, 0.37 * 1.14, 66)
        for px_, py_, r in ((0, 45, 100), (0, -65, 76)):
            for i in range(-6, 7):
                x = i * r / 6.6
                h = math.sqrt(max(0, r * r - x * x)) * 0.96
                if py_ == 45:
                    tp.line([T_(x, py_ - h), T_(x, py_ + h)], 1.6, (180, 110, 50))
                else:
                    tp.line([T_(x, py_ - h), T_(x, py_ + h * 0.5)], 1.6, (180, 110, 50))
        tp.circle(*T_(0, -45), 13, fill=(40, 24, 18), outline=(220, 60, 40), w=3)
        for i in range(6):
            tp.line([T_((i - 2.5) * 5, -100), T_((i - 2.5) * 8.8, 77)], 1.3, (250, 244, 225))
        P.notas(tp, t, 60, 140, 120, 220, 4, (255, 214, 90), 1.0)
        P.notas(tp, t + 1, 330, 430, 110, 170, 3, (255, 214, 90), 1.0)


SPEC = P.spec(
    647, "naranja", "folk", ['UNA GUITARRA', 'HECHA CON', 'FÓSFOROS'], 'Jack Hall', 'usados', '¿¡DE FÓSFOROS!?',
    fondos=[(None, 100), ('Primero', 131), ('Y suenan', 91)],
    poses=[(None, 'señala'), ('usados', 'susto'), ('Jack Hall', 'explica'), ('Primero', 'explica'), ('uno por uno', 'susto'), ('Suenan de', 'festeja'), ('Hasta los', 'festeja'), ('Vos tendrias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Jack Hall', 'Primero', 'JACK HALL,', 'MARINERO INGLÉS'), ('Primero', 'Y suenan', 'VIOLÍN: MÁS DE', '18.000 FÓSFOROS'), ('Y suenan', 'Vos tendrias', '¡Y SUENAN', 'DE VERDAD!')],
    preg=('Vos tendrias', '¿Tendrías tanta', 'paciencia?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'Primero', 'q': 'Y suenan'})
