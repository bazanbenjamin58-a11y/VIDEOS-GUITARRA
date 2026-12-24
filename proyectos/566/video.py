"""566 El tema que se escribió para un solo saxo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=566, nombre='El tema que se escribió para un solo saxo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 64),
           texto='¡El tema de la Pantera Rosa se escribió para un solo músico! Henry Mancini imaginó a un ladrón caminando en puntas de pie, y quiso el sonido de Plas Johnson, un saxofonista. Le armó la melodía a su medida. Y según contó él, la grabaron en apenas dos tomas. ¿A que ahora vas a caminar en puntas de pie?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("s", "s"), 2.6) and 1
    B = (22, 16, 32)
    P.tit(tp, w, "A LA MEDIDA DEL SAXO" if k else "EN PUNTAS DE PIE…", AC, m=36)
    if not k:
        tp.rect(34, 82, 446, 360, fill=(50, 34, 90))
        tp.circle(366, 134, 31, fill=(255, 238, 190))
        for i in range(16):
            tp.circle(48 + (i * 97) % 390, 92 + (i * 53) % 110, 1.8 + abs(math.sin(t * 2 + i)), fill=(220, 210, 255))
        for x, h in ((34, 96), (104, 130), (190, 84), (262, 118), (350, 100)):
            tp.rect(x, 300 - h, min(446, x + 84), 306, fill=(34, 24, 64))
            for i in range(int(h / 26)):
                for j in range(3):
                    if (i * 3 + j * 5 + x) % 4 == 0:
                        tp.rect(x + 12 + j * 22, 310 - h + i * 25, min(442, x + 24 + j * 22), 324 - h + i * 25, fill=(255, 214, 110))
        tp.rect(34, 302, 446, 360, fill=(110, 60, 110), outline=B, w=4)
        for i in range(12):
            for j in range(2):
                tp.arc(50 + i * 34 + (17 if j else 0) if 50 + i * 34 + (17 if j else 0) < 430 else 50, 320 + j * 20, 15, 0, 180, 3, (80, 40, 84))
        c = (t * 0.17) % 1
        x = 84 + 310 * c
        p = (t * 1.5) % 1
        lv = abs(math.sin(math.pi * p))
        for i in range(6):
            xx = x - 22 - i * 26
            if xx > 52:
                tp.ellipse(xx - 7, 304 + (i % 2) * 6, xx + 7, 310 + (i % 2) * 6, fill=(255, 130, 190))
        y = 306 - 8 * lv
        for d in (-1, 1):
            q = lv if d > 0 else 0
            tp.line([(x + d * 7, y - 54), (x + d * 13 + 10 * q, y - 28 - 6 * q), (x + d * 9 + 8 * q, y - 6 * q)], 13, B)
        tp.poly(P.suave([(x - 24, y - 50), (x - 21, y - 104), (x, y - 116), (x + 22, y - 104), (x + 24, y - 50), (x, y - 44)]), fill=(30, 28, 44), outline=B, w=4)
        for i in range(3):
            tp.line([(x - 22, y - 62 - i * 15), (x + 22, y - 62 - i * 15)], 6, (240, 236, 246))
        tp.circle(x + 5, y - 132, 23, fill=(240, 200, 168), outline=B, w=4)
        tp.rect(x - 15, y - 142, x + 28, y - 127, fill=B, r=5)
        for d in (4, 17):
            tp.circle(x + d, y - 135, 4, fill=WHITE)
            tp.circle(x + d + 1.4, y - 135, 2, fill=B)
        tp.poly(P.suave([(x - 19, y - 141), (x - 12, y - 160), (x + 14, y - 161), (x + 27, y - 143), (x + 4, y - 149)]), fill=B)
        tp.line([(x + 15, y - 96), (x + 34, y - 88 - 4 * lv), (x + 40, y - 108 - 4 * lv)], 9, B)
        tp.circle(x - 38, y - 92, 21, fill=(196, 150, 90), outline=B, w=4)
        tp.text(x - 38, y - 92, "$", "arialblack", 23, B)
        tp.line([(x - 18, y - 100), (x - 27, y - 110)], 7, B)
    else:
        tp.rect(34, 82, 446, 360, fill=(110, 40, 96))
        P.rayos(tp, 240, 220, 104, 126, 20, (150, 60, 126), t * 0.4, 12)
        s = math.sin(t * 2.6)
        P.figura(tp, 150, 350, 1.14, (250, 170, 206), pelo=(26, 20, 24), piel=(108, 70, 50), brazos=(-70, 44), codos=(-10, 0), falda=None, largo=False, pant=(44, 34, 66), borde=B)
        z = P.giro(244, 230, 1.0, 12 + 4 * s)
        cu = [z(-66, -66), z(-42, -76), z(-22, -66), z(-6, -30), z(10, 40), z(28, 72), z(58, 74), z(76, 46), z(80, -4)]
        tp.line(P.suave(cu)[:-6], 27, B)
        tp.line(P.suave(cu)[:-6], 18, (255, 206, 90))
        tp.poly([z(62, 22), z(94, 22), z(112, -34), z(46, -34)], fill=(255, 206, 90), outline=B, w=5)
        tp.ellipse(z(79, -34)[0] - 34, z(79, -34)[1] - 10, z(79, -34)[0] + 34, z(79, -34)[1] + 10, fill=(150, 90, 40), outline=B, w=4)
        for i, (a, b_) in enumerate(((-14, -46), (-7, -18), (0, 10), (8, 36))):
            on = int(t * 5) % 4 == i
            tp.circle(*z(a, b_), 9, fill=(255, 120, 180) if on else (250, 240, 214), outline=B, w=3)
        for i in range(5):
            u = (t * 0.32 + i / 5) % 1
            P.nota(tp, 336 + 30 * math.sin(u * 7 + i) + 36 * u, 196 - 58 * u, 0.6 + 0.5 * u, (255, 190, 226) if i % 2 else (255, 226, 120))
        tp.rect(286, 316, 436, 352, fill=(255, 190, 226), outline=B, w=4, r=10)
        n = 1 + (t > TT["d"]) if TT else 1 + int(t) % 2
        tp.text(361, 334, "TOMA %d" % n, "arialblack", 21, B)


SPEC = P.spec(
    566, "violeta", "lofi", ['LA PANTERA ROSA', 'SE ESCRIBIÓ PARA', 'UN SOLO MÚSICO'], 'Henry', 'musico', '¿¡PARA UNO!?',
    fondos=[(None, 89), ('sonido', 147), ('grabaron', 87)],
    poses=[(None, 'señala'), ('musico', 'susto'), ('Henry', 'explica'), ('sonido', 'explica'), ('dos tomas', 'festeja'), ('vas a caminar', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Henry', 'sonido', 'MANCINI PENSÓ', 'EN UN LADRÓN'), ('sonido', 'grabaron', 'PLAS JOHNSON,', 'SAXOFONISTA'), ('grabaron', 'A que ahora', '¡LISTO EN', 'DOS TOMAS!')],
    preg=('A que ahora', '¿Vas a caminar', 'en puntas de pie?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'s': 'sonido', 'd': 'dos tomas'})
