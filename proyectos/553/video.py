"""553 El nene que encontró a Bach en una tienda."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=553, nombre='El nene que encontró a Bach en una tienda', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 66),
           texto='¡La obra más famosa para cello estaba juntando polvo en una tienda! A los trece años, Pau Casals revolvía partituras usadas en Barcelona, y encontró las suites de Bach. Casi nadie las tocaba enteras. Las practicó doce años antes de animarse a tocarlas en público. ¡Hoy las toca todo el mundo! ¿Qué tesoro encontraste vos?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("s", "p"), 2.2)
    B = (62, 32, 20)
    P.tit(tp, w, ("PARTITURAS USADAS", "¡ERAN DE BACH!", "DOCE AÑOS DESPUÉS")[k], AC, m=36)
    if k < 2:
        tp.rect(40, 82, 440, 356, fill=(150, 98, 62))
        for r in range(2):
            y = 158 + r * 74
            for i in range(17):
                h = 38 + (i * 23 + r * 11) % 24
                x = 46 + i * 23.4
                tp.rect(x, y - h, x + 18, y, fill=((206, 160, 100), (180, 80, 60), (110, 130, 110), (226, 200, 150), (120, 90, 120))[(i * 3 + r) % 5], outline=B, w=2)
                tp.line([(x + 4, y - h + 9), (x + 14, y - h + 9)], 2.5, (250, 236, 200))
            tp.rect(40, y, 440, y + 11, fill=(108, 66, 40), outline=B, w=2)
        tp.rect(40, 316, 440, 356, fill=(108, 66, 40), outline=B, w=3)
        for i in range(12):
            u = (t * 0.09 + i / 12) % 1
            tp.circle(60 + (i * 83) % 370, 100 + 210 * u, 2.2, fill=(250, 232, 190))
        s = math.sin(t * 4)
        P.figura(tp, 126, 352, 0.92, (96, 110, 130), pelo=(70, 46, 34), brazos=(26, 60 + 6 * s) if k == 0 else (120, 120), codos=(-60, -50) if k == 0 else (30, 30), boca=0.2 if k == 0 else 0.9, falda=None, largo=False, pant=(110, 80, 60), borde=B)
        tp.poly(P.suave([(100, 172), (108, 158), (128, 153), (148, 158), (154, 172), (127, 168)]), fill=(120, 80, 54), outline=B, w=3)
        tp.poly([(212, 316), (430, 316), (418, 258), (224, 258)], fill=(214, 164, 104), outline=B, w=4)
        for i in range(6):
            x = 234 + i * 30
            tp.poly([(x, 262), (x + 26, 258), (x + 30, 238 - (i % 3) * 4), (x + 3, 242 - (i % 3) * 4)], fill=(250, 240, 214), outline=B, w=2)
        tp.text(321, 288, "USADAS", "arialblack", 23, B)
        if k == 1:
            u = smooth(min(1, (t - TT["s"]) / 0.6)) if TT else 1
            y = 236 - 54 * u + 3 * math.sin(t * 3)
            P.rayos(tp, 320, y - 8, 76, 100, 16, (255, 220, 120), t, 9)
            tp.rect(262, y - 72, 378, y + 58, fill=(255, 248, 226), outline=B, w=5)
            tp.text(320, y - 50, "J. S. BACH", "arialblack", 16.5, (180, 50, 36))
            for j in range(3):
                for i in range(5):
                    tp.line([(272, y - 28 + j * 27 + i * 3.6), (368, y - 28 + j * 27 + i * 3.6)], 1.1, (130, 100, 80))
                for i in range(6):
                    tp.circle(282 + i * 15, y - 14 + j * 27 - (i * 5 + j * 3) % 13, 3.2, fill=B)
    else:
        tp.rect(40, 82, 440, 356, fill=(120, 40, 40))
        for i in range(10):
            x = 40 + i * 40
            tp.poly([(x, 82), (x + 40, 82), (x + 34, 306), (x + 6, 306)], fill=(150, 52, 48) if i % 2 else (134, 46, 44))
        tp.rect(40, 306, 440, 356, fill=(170, 112, 64))
        tp.ellipse(120, 306, 360, 346, fill=(230, 180, 110))
        s = math.sin(t * 3.4)
        P.figura(tp, 236, 340, 1.12, (46, 44, 60), pelo=(70, 46, 34), brazos=(0, 0), falda=None, largo=False, pant=(38, 36, 50), boca=0.1, borde=B)
        z = P.giro(244, 274, 0.6, 5)
        tp.line([z(0, 98), z(2, 128)], 5, B)
        tp.poly(P.suave([z(-36, -70), z(-52, -40), z(-34, -6), z(-60, 40), z(-54, 88), z(0, 104), z(54, 88), z(60, 40), z(34, -6), z(52, -40), z(36, -70), z(0, -78)]), fill=(186, 98, 48), outline=B, w=5)
        tp.poly([z(-8, -74), z(8, -74), z(7, -176), z(-7, -176)], fill=(70, 44, 34), outline=B, w=3)
        tp.circle(*z(0, -184), 9, fill=(186, 98, 48), outline=B, w=3)
        for d in (-1, 1):
            tp.line([z(d * 22, 4), z(d * 25, 32)], 4, B)
        for i in range(4):
            tp.line([z(-6 + i * 4, 62), z(-4 + i * 2.6, -172)], 1.4, (250, 230, 190))
        bx = 52 * s
        tp.line([z(-86 + bx, 10), z(104 + bx, 22)], 7, B)
        tp.line([z(-86 + bx, 10), z(104 + bx, 22)], 3.5, (240, 214, 160))
        mx, my = z(98 + bx, 22)
        tp.line([(268, 206), (300 + 14 * s, 244), (mx, my)], 17, B)
        tp.line([(268, 206), (300 + 14 * s, 244), (mx, my)], 11, (46, 44, 60))
        tp.circle(mx, my, 9, fill=(238, 194, 158), outline=B, w=3)
        P.notas(tp, t, 70, 150, 110, 250, 3, (255, 224, 150), 1.0)
        P.notas(tp, t + 1.7, 340, 420, 100, 200, 3, (255, 224, 150), 1.0)


SPEC = P.spec(
    553, "lacre", "vals", ['ESTA MÚSICA', 'JUNTABA POLVO', 'EN UNA TIENDA'], 'trece', 'polvo', '¡QUÉ TESORO!',
    fondos=[(None, 107), ('Barcelona', 98), ('practico', 87)],
    poses=[(None, 'señala'), ('polvo', 'susto'), ('trece', 'explica'), ('suites', 'festeja'), ('practico', 'explica'), ('tesoro', 'señala')],
    dibujo=dibujo,
    tarjetas=[('trece', 'Casi nadie', 'PAU CASALS, 13 AÑOS,', 'BARCELONA, 1890'), ('Casi nadie', 'Hoy las', 'DOCE AÑOS', 'PRACTICÁNDOLAS'), ('Hoy las', 'Que tesoro', 'LAS SUITES', 'PARA CELLO DE BACH')],
    preg=('Que tesoro', '¿Qué tesoro', 'encontraste vos?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'s': 'suites', 'p': 'practico'})
