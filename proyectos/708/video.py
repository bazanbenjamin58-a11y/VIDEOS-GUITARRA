"""708 La maquinita que sonaba de verdad."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=708, nombre='La maquinita que sonaba de verdad', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 80),
           texto='¡La baterista más famosa de los ochenta era una máquina… y la inventó un guitarrista! Roger Linn estaba cansado de las cajas de ritmos: decía que sonaban a grillos. Entonces grabó a un baterista de verdad, golpe por golpe, y lo metió en un chip. Así salió, en mil novecientos ochenta, la LM-1. La usaron Prince, Queen y Michael Jackson. ¿Preferís baterista o maquinita?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("e", "s"), 2.3)
    B = (34, 20, 54)
    P.tit(tp, w, ("¿GRILLOS?", "GOLPE POR GOLPE", "¡AHORA SÍ!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def linn(x, y, e, **o):
        P.figura(tp, x, y, e, (240, 150, 70), pelo=(110, 70, 44), falda=None, largo=True, pant=(70, 90, 150), borde=B, **o)

    def maquina(x, y, e, on):
        z = P.giro(x, y, e, 0)
        tp.poly([z(-92, -56), z(92, -56), z(104, 50), z(-104, 50)], fill=(70, 66, 84), outline=B, w=6 * e)
        for d in (-1, 1):
            tp.poly([z(d * 92, -58), z(d * 106, -58), z(d * 118, 52), z(d * 104, 52)], fill=(170, 100, 60), outline=B, w=4 * e)
        tp.poly([z(-80, -46), z(-16, -46), z(-17, -22), z(-82, -22)], fill=(60, 10, 20), outline=B, w=3 * e)
        q = z(-49, -34)
        tp.text(q[0], q[1], "120", "arialblack", 21 * e, (255, 70, 80))
        q = z(40, -34)
        tp.text(q[0], q[1], "LM-1", "arialblack", 22 * e, (255, 210, 110))
        for f in range(2):
            for i in range(6):
                a, b = z(-90 + i * 31, -10 + f * 28), z(-65 + i * 31, 12 + f * 28)
                tp.rect(a[0], a[1], b[0], b[1], fill=((255, 220, 110), (255, 120, 190), (120, 220, 255))[(i + f) % 3] if (i + f * 6) in on else (150, 146, 170), outline=B, w=3 * e, r=3)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(120, 90, 180))
        tp.rect(34, 326, 446, 360, fill=(80, 56, 130))
        linn(128, 352, 1.02, brazos=(152, 152), codos=(48, 48), boca=-0.6)
        tp.rect(254, 270, 420, 336, fill=(200, 196, 210), outline=B, w=6, r=8)
        for i in range(4):
            tp.circle(282 + i * 36, 288, 9, fill=(90, 80, 110), outline=B, w=3)
            on = int(t * 6) % 4 == i
            tp.rect(270 + i * 36, 306, 294 + i * 36, 324, fill=(255, 120, 120) if on else (120, 110, 140), outline=B, w=3, r=3)
        for i, (x, y) in enumerate(((286, 236), (384, 214))):
            q = 5 * abs(math.sin(t * 8 + i * 1.6))
            for d in (-1, 1):
                tp.line([(x + d * 4, y - q), (x + d * 20 + 8, y - 20 - q), (x + d * 26 + 10, y + 12 - q)], 5, B)
            tp.ellipse(x - 34, y - 13 - q, x + 26, y + 13 - q, fill=(120, 200, 90), outline=B, w=4)
            tp.circle(x - 32, y - 5 - q, 15, fill=(140, 220, 100), outline=B, w=4)
            tp.circle(x - 36, y - 8 - q, 4, fill=B)
            for d in (0, 1):
                tp.line([(x - 40 + d * 9, y - 18 - q), (x - 56 + d * 22, y - 42 - q)], 4, B)
        for i, (x, y) in enumerate(((290, 158), (390, 134), (250, 118))):
            if (int(t * 5) + i) % 3:
                tp.text(x, y, "CRI", "arialblack", 25, (255, 240, 150))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(50, 40, 90))
        a = abs(math.sin(t * 6))
        tp.circle(120, 292, 52, fill=(230, 80, 90), outline=B, w=6)
        tp.circle(120, 292, 41, fill=(246, 240, 230), outline=B, w=3)
        tp.rect(48, 214, 100, 246, fill=(230, 80, 90), outline=B, w=5, r=4)
        tp.ellipse(46, 206, 102, 222, fill=(246, 240, 230), outline=B, w=4)
        q = 7 * math.sin(t * 6)
        tp.line([(186, 350), (186, 214)], 6, (200, 200, 214))
        tp.line([(150, 212 - q), (222, 212 + q)], 9, (255, 210, 90))
        tp.line([(74, 206 - 34 * a), (112, 164 - 26 * a)], 8, (240, 200, 140))
        tp.line([(116, 160 - 26 * a), (172, 100)], 27, B)
        tp.line([(116, 160 - 26 * a), (172, 100)], 18, (90, 200, 190))
        tp.circle(114, 162 - 26 * a, 13, fill=(244, 206, 170), outline=B, w=4)
        P.rayos(tp, 74, 210, 32, 46, 8, (255, 240, 150), t, 5) if a < 0.3 else None
        for i in range(3):
            u = (t * 0.9 + i / 3) % 1
            x = 208 + 74 * u
            tp.poly([(x, 262), (x + 18, 274), (x, 286)], fill=(255, 220, 110))
            tp.line([(x - 16, 274), (x, 274)], 6, (255, 220, 110))
        for i in range(4):
            for d in (0, 1):
                y = 226 + i * 30
                tp.line([(306 if d == 0 else 418, y), (292 if d == 0 else 432, y)], 8, (200, 206, 220))
        tp.rect(306, 206, 418, 336, fill=(40, 120, 100), outline=B, w=6, r=8)
        for i in range(9):
            h = 6 + 24 * abs(math.sin(i * 1.9 + int(t * 6)))
            tp.line([(324 + i * 9.6, 262 - h), (324 + i * 9.6, 262 + h)], 5, (190, 255, 210))
        tp.text(362, 316, "CHIP", "arialblack", 20, (230, 255, 240))
        tp.text(316, 128, ("¡PUM!", "¡TAC!", "¡TSS!")[int(t * 2) % 3], "arialblack", 40, (255, 150, 210))
    else:
        tp.rect(34, 82, 446, 360, fill=(120, 40, 140))
        for i in range(12):
            q = i * math.pi / 6 + t * 0.3
            tp.poly([(min(446, max(34, a)), min(360, max(82, b))) for a, b in ((240, 210), (240 + 330 * math.cos(q), 210 + 330 * math.sin(q)), (240 + 330 * math.cos(q + 0.26), 210 + 330 * math.sin(q + 0.26)))], fill=(150, 60, 170))
        tp.rect(34, 318, 446, 360, fill=(70, 24, 90))
        on = {(0, 6, 2), (6, 3, 8), (0, 4, 10), (6, 1, 9)}
        pat = ((0, 7), (6,), (3, 9), (6, 1))[int(t * 5) % 4]
        maquina(240, 262, 1.1, pat)
        linn(94, 346, 0.84, brazos=(150, 40), codos=(20, 30), boca=1.0, guita=None)
        P.figura(tp, 392, 346, 0.84, (90, 60, 200), pelo=(30, 24, 30), piel=(196, 140, 104), brazos=(40, 150), codos=(30, 20), boca=1.0, falda=None, largo=False, pant=(90, 60, 200), borde=B)
        P.notas(tp, t, 176, 310, 186, 126, 4, (255, 220, 110), 0.8)


SPEC = P.spec(
    708, "violeta", "pop", ['LA BATERÍA DE', 'LOS OCHENTA ERA', 'UNA MÁQUINA'], 'Roger', 'una maquina', '¿¡UNA MÁQUINA!?',
    fondos=[(None, 86), ('Entonces', 87), ('La usaron', 103)],
    poses=[(None, 'señala'), ('una maquina', 'susto'), ('Roger', 'explica'), ('a grillos', 'susto'), ('Entonces', 'explica'), ('Asi salio', 'festeja'), ('La usaron', 'festeja'), ('Preferis', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Roger', 'Entonces', 'ROGER LINN,', 'GUITARRISTA'), ('Entonces', 'La usaron', 'GOLPES DE VERDAD', 'EN UN CHIP'), ('La usaron', 'Preferis', 'PRINCE, QUEEN Y', 'MICHAEL JACKSON')],
    preg=('Preferis', '¿Preferís baterista', 'o maquinita?'),
    lado='der', transicion='fundido', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'e': 'Entonces', 's': 'Así salió'})
