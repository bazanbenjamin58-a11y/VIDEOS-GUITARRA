"""536 La flor de la canela era una lavandera."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=536, nombre='La flor de la canela era una lavandera', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 68),
           texto='¡La flor de la canela era una lavandera! Se llamaba Victoria Angulo, vivía en Lima, y cruzaba el puente con una elegancia que llamaba la atención. Chabuca Granda le escribió un vals, y se lo cantó en su cumpleaños, en mil novecientos cincuenta. ¡Y dio la vuelta al mundo! ¿A quién le escribirías una canción?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("x", "x"), 2.4) and 1
    B = (58, 24, 20)
    P.tit(tp, w, "¡FELIZ CUMPLEAÑOS!" if k else "VICTORIA ANGULO", AC, m=36 if k else 40)
    if not k:
        tp.rect(40, 84, 440, 352, fill=(255, 214, 160))
        tp.circle(338, 142, 32, fill=(255, 240, 190))
        for x0, x1, y0, col in ((44, 128, 158, (240, 170, 110)), (128, 214, 138, (250, 226, 180)), (214, 300, 166, (214, 120, 100)), (300, 380, 176, (246, 206, 150)), (380, 438, 164, (200, 130, 120))):
            tp.rect(x0, y0, x1, 290, fill=col, outline=(150, 90, 70), w=3)
            m_ = (x0 + x1) / 2
            tp.rect(m_ - 24, y0 + 18, m_ + 24, y0 + 58, fill=(120, 70, 44), outline=(90, 50, 34), w=3)
            for q in (-14, 0, 14):
                tp.rect(m_ + q - 5, y0 + 24, m_ + q + 5, y0 + 46, fill=(255, 224, 150))
        tp.rect(40, 296, 440, 352, fill=(104, 164, 180))
        for i in range(9):
            u = (t * 14 + i * 46) % 380
            tp.arc(50 + u, 324 + (i % 3) * 10, 9, 190, 350, 3, (190, 226, 230))
        yp = lambda x: 292 - 24 * math.sin(math.pi * (x - 40) / 400)
        tp.poly([(40 + i * 20, yp(40 + i * 20)) for i in range(21)] + [(440 - i * 20, yp(440 - i * 20) + 17) for i in range(21)], fill=(170, 106, 60), outline=B, w=4)
        for i in range(1, 20):
            tp.line([(40 + i * 20, yp(40 + i * 20) + 2), (40 + i * 20, yp(40 + i * 20) + 15)], 2, (120, 70, 40))
        for x in (110, 240, 370):
            tp.rect(x - 7, yp(x) + 17, x + 7, 340, fill=(130, 80, 48), outline=B, w=3)
        u = min(1, t / TT["x"]) if TT else (t % 8) / 8
        x = 108 + 252 * u
        s = math.sin(t * 6)
        P.figura(tp, x + 3 * s, yp(x) + 4, 0.86, (250, 240, 220), pelo=(34, 24, 24), piel=(134, 86, 58), brazos=(24 + 10 * s, 24 - 10 * s), falda="larga", largo=False, borde=B, paso_=5 * s)
        for i, (a, b) in enumerate(((-24, -170), (-20, -180), (-12, -187), (20, -178))):
            tp.circle(x + 3 * s + a * 0.86, yp(x) + 4 + b * 0.86, 5, fill=WHITE, outline=B, w=1.5)
        for i in range(5):
            v = (t * 0.5 + i * 0.2) % 1
            fx, fy = x - 20 - 84 * v, yp(x) - 120 + 14 * math.sin(v * 9 + i) + 40 * v
            if 50 < fx < 430:
                for q in range(5):
                    tp.circle(fx + 5 * math.cos(q * 1.257 + t), fy + 5 * math.sin(q * 1.257 + t), 4 * (1 - v * 0.5), fill=WHITE)
                tp.circle(fx, fy, 3, fill=(250, 200, 70))
    else:
        tp.rect(40, 84, 440, 352, fill=(146, 62, 58))
        for i in range(8):
            x = 52 + i * 50
            tp.poly([(x, 92), (x + 40, 92), (x + 20, 122)], fill=((250, 200, 90), (120, 190, 170), (246, 236, 214))[i % 3], outline=B, w=2)
        tp.line([(40, 92), (440, 92)], 3, B)
        tp.rect(40, 330, 440, 352, fill=(110, 60, 44))
        s = math.sin(t * 5)
        P.figura(tp, 122, 344, 0.98, (60, 120, 130), pelo=(70, 40, 30), brazos=(40 * s, 0), boca=0.4 + 0.5 * abs(math.sin(t * 6)), guita="criolla", falda="larga", largo=False, borde=B)
        P.figura(tp, 372, 344, 0.98, (250, 240, 220), pelo=(34, 24, 24), piel=(134, 86, 58), brazos=(30, 30), codos=(-118 + 8 * s, -118 + 8 * s), falda="larga", largo=False, borde=B)
        for a, b in ((-24, -170), (-20, -181), (-12, -189), (20, -179)):
            tp.circle(372 + a * 0.98, 344 + b * 0.98, 5.5, fill=WHITE, outline=B, w=1.5)
        tp.rect(214, 286, 306, 346, fill=(250, 226, 190), outline=B, w=4, r=5)
        tp.rect(228, 254, 292, 288, fill=(250, 180, 190), outline=B, w=4, r=5)
        for i in range(4):
            tp.circle(236 + i * 16, 260, 7, fill=WHITE)
        for i in range(3):
            x = 242 + i * 18
            tp.rect(x - 3, 234, x + 3, 254, fill=((120, 190, 170), (250, 200, 90), (200, 90, 90))[i], outline=B, w=1.5)
            f = 2.4 * math.sin(t * 13 + i * 2)
            tp.poly([(x - 5, 232), (x + f, 215 - abs(f)), (x + 5, 232)], fill=(255, 214, 90))
        P.notas(tp, t, 196, 300, 210, 132, 4, (255, 226, 150), 0.9)


SPEC = P.spec(
    536, "lacre", "vals", ['LA FLOR DE', 'LA CANELA ERA', 'LAVANDERA'], 'Victoria', 'canela', '¿LAVANDERA?',
    fondos=[(None, 98), ('Chabuca', 156), ('vuelta', 100)],
    poses=[(None, 'señala'), ('canela', 'susto'), ('Victoria', 'explica'), ('Chabuca', 'explica'), ('vuelta', 'festeja'), ('escribirias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Victoria', 'Chabuca', 'VICTORIA ANGULO,', 'DEL RÍMAC, LIMA'), ('Chabuca', 'dio', 'CHABUCA GRANDA', 'LE HIZO UN VALS'), ('dio', 'escribirias', 'CUMPLEAÑOS', 'DE 1950')],
    preg=('escribirias', '¿A quién le', 'harías una canción?'),
    lado='izq', transicion='fundido', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Chabuca'})
