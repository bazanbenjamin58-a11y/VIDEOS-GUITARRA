"""543 El trombón gigante de cartón."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=543, nombre='El trombón gigante de cartón', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 70),
           texto='¡Un trombón gigante, hecho con tubos de cartón! Gerardo Masana metió unos tubos adentro de otros, les puso rueditas, y lo llamó bass pipe a vara. Fue uno de los primeros inventos de un grupo argentino que nació en mil novecientos sesenta y siete: ¡Les Luthiers! ¿Con qué cosa de tu casa armarías un instrumento?')


def dibujo(tp, w, h, t, ki):
    B = (16, 26, 16)
    k = 1 if TT and t >= TT["x"] or not TT and t % 6 > 3.4 else 0
    P.tit(tp, w, "¡LES LUTHIERS!" if k else "BASS PIPE A VARA", COLOR, m=42 if k else 38)
    tp.rect(34, 82, 446, 360, fill=(96, 34, 44))
    for i in range(10):
        x = 34 + i * 41.2
        tp.poly([(x, 82), (x + 20, 82), (x + 17 + 2 * math.sin(t + i), 326), (x + 3, 326)], fill=(116, 42, 52))
    tp.rect(34, 322, 446, 360, fill=(130, 84, 56), outline=B, w=3)
    ca, ca2 = (206, 156, 100), (232, 188, 130)

    def tubo(x0, x1, y, r, col):
        tp.rect(x0, y - r, x1, y + r, fill=col, outline=B, w=4)
        for i in range(int((x1 - x0) / 16)):
            a = x0 + 6 + i * 16
            if a + 10 < x1 - 3:
                tp.line([(a, y + r - 3), (a + 10, y - r + 3)], 2, tuple(int(c * 0.86) for c in col))

    def smoking(x, y, e, pelo, brazos, codos=(0, 0), boca=0.0, lentes=False, barba=None):
        P.figura(tp, x, y, e, (30, 32, 44), pelo=pelo, brazos=brazos, codos=codos, falda=None, largo=False, pant=(30, 32, 44), borde=B, boca=boca, lentes=lentes, barba=barba)
        tp.poly([(x - 11 * e, y - 145 * e), (x + 11 * e, y - 145 * e), (x, y - 98 * e)], fill=WHITE)
        for d in (-1, 1):
            tp.poly([(x, y - 139 * e), (x + d * 12 * e, y - 146 * e), (x + d * 12 * e, y - 132 * e)], fill=(220, 50, 60), outline=B, w=2)
    if not k:
        s = math.sin(t * 2.6)
        sl = 34 * s
        # carro con ruedas
        for x in (214, 400):
            tp.circle(x, 332, 17, fill=(70, 74, 84), outline=B, w=4)
            for q in range(3):
                a = t * 3 * (1 if s > 0 else -1) + q * 2.09
                tp.line([(x, 332), (x + 12 * math.cos(a), 332 + 12 * math.sin(a))], 3, (200, 206, 216))
        tp.line([(200, 312), (418, 312)], 12, B)
        tp.line([(202, 312), (416, 312)], 6, (180, 186, 196))
        for x in (232, 388):
            tp.line([(x, 312), (x, 176)], 10, B)
            tp.line([(x, 310), (x, 178)], 5, (180, 186, 196))
        for i, (y, r, f) in enumerate(((288, 20, 1), (240, 17, -0.8), (197, 14, 0.7), (160, 11, -0.6))):
            tubo(196 + sl * f, 300, y, r - 5, ca2)
            tubo(262, 430, y, r, ca)
            tp.ellipse(424, y - r, 438, y + r, fill=(80, 50, 34), outline=B, w=3)
        for i in range(3):
            u = (t * 1.1 + i / 3) % 1
            tp.arc(410, 134, 10 + 30 * u, 200, 340, 4, COLOR)
        smoking(116, 350, 1.0, (60, 40, 32), (20, 78 + 14 * s), (-70, 14), boca=0.6, barba=None)
        z = 1 + 0.08 * math.sin(t * 9)
        tp.text(262, 114, "¡BUUUUM!", "arialblack", 25 * z, COLOR)
    else:
        for i in range(3):
            tp.poly([(120 + i * 120 - 14, 82), (120 + i * 120 + 14, 82), (120 + i * 120 + 54, 340), (120 + i * 120 - 54, 340)], fill=(140, 62, 70))
        s = math.sin(t * 5)
        # manguera con embudo, lata con mástil y tubo
        smoking(110, 350, 0.98, (50, 36, 30), (60, 60), (-90, -90), boca=0.4, lentes=True)
        smoking(240, 350, 1.04, (90, 60, 40), (34, 34), (-80, -80), barba=(70, 48, 36))
        smoking(372, 350, 0.98, (40, 32, 34), (60, 60), (-90, -90), boca=0.5)
        # 1: tubo de cartón como flauta
        tp.line([(110, 206), (74, 250 + 3 * s)], 22, B)
        tp.line([(110, 206), (75, 249 + 3 * s)], 15, ca)
        # 2: lata con mástil
        tp.line([(226, 276), (300, 206)], 13, B)
        tp.line([(226, 276), (299, 207)], 7, (150, 96, 56))
        tp.rect(200, 252, 252, 304, fill=(190, 200, 210), outline=B, w=4, r=6)
        tp.rect(204, 268, 248, 286, fill=(220, 60, 60))
        tp.circle(226, 277, 7, fill=B)
        for q in (-3, 3):
            tp.line([(222 + q, 284 + q), (296 + q, 210 + q)], 1.6, WHITE)
        # 3: embudo
        tp.poly(P.suave([(372, 200), (398, 218), (420, 236 - 4 * s), (412, 268), (392, 250), (372, 212)]), fill=(250, 170, 60), outline=B, w=4)
        P.notas(tp, t, 60, 420, 155, 111, 5, COLOR, 0.8)
        tp.rect(34, 354, 446, 361, fill=(130, 84, 56))


SPEC = P.spec(
    543, "lima", "pop", ['UN TROMBÓN', 'GIGANTE HECHO', 'DE CARTÓN'], 'Masana', 'carton', '¿DE CARTÓN?',
    fondos=[(None, 104), ('rueditas', 96), ('Luthiers', 91)],
    poses=[(None, 'señala'), ('carton', 'susto'), ('Masana', 'explica'), ('rueditas', 'explica'), ('Luthiers', 'festeja'), ('armarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Masana', 'Fue uno', 'GERARDO MASANA', 'Y SU BASS PIPE'), ('Fue uno', 'Luthiers', 'BUENOS AIRES,', '1967'), ('Luthiers', 'armarias', '¡NACEN', 'LES LUTHIERS!')],
    preg=('armarias', '¿Con qué armarías', 'un instrumento?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Luthiers'})
