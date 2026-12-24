"""557 El techo que rompió una guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=557, nombre='El techo que rompió una guitarra', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 66),
           texto='¡La costumbre de romper guitarras empezó por un techo bajo! En mil novecientos sesenta y cuatro, Pete Townshend, de los Who, tocaba en un pub, levantó la guitarra, y le partió el clavijero contra el techo. Algunos se rieron, y él la hizo pedazos. ¡A la semana, el público volvió a pedirlo! ¿Vos romperías la tuya?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "r"), 1.9)
    B = (52, 20, 22)
    P.tit(tp, w, ("TECHO BAJITO…", "¡CRAC!", "¡YA FUE, LA ROMPO!")[k], AC, m=34 if k == 2 else 44)
    tp.rect(40, 82, 446, 360, fill=(110, 46, 50))
    for r in range(8):
        for i in range(7):
            x = 40 + i * 64 - (32 if r % 2 else 0)
            tp.rect(max(40, x), 118 + r * 26, max(40, min(446, x + 64)), 144 + r * 26, outline=(92, 36, 42), w=2)
    tp.rect(40, 82, 446, 116, fill=(214, 184, 140), outline=B, w=4)
    for x in (110, 210, 310, 410):
        tp.line([(x, 84), (x, 114)], 3, (170, 136, 96))
    tp.rect(40, 318, 446, 360, fill=(136, 86, 56), outline=B, w=3)
    for i, (x, h) in enumerate(((66, 96), (404, 104))):
        tp.rect(x - 24, 318 - h, x + 36, 318, fill=(40, 34, 40), outline=B, w=4, r=5)
        for y in (318 - h + 26, 318 - 28):
            tp.circle(x + 6, y, 17 + 1.5 * abs(math.sin(t * 9 + i)), fill=(80, 72, 82), outline=(20, 16, 20), w=3)
    s = math.sin(t * 6)
    cx = 236
    if k == 0:
        u = min(1, max(0, (t - TT["l"]) / 0.9)) if TT else (t % 1.9) / 1.9
        P.figura(tp, cx, 350, 1.0, (240, 240, 244), pelo=(70, 44, 32), brazos=(20 + 120 * u, 20 + 120 * u), codos=(-40 + 60 * u, -40 + 60 * u), boca=0.4, falda=None, largo=False, pant=(50, 60, 110), borde=B)
        guitar(tp, cx + 6, 262 - 78 * u, 0.26, 78 - 60 * u, "electrica")
        if u > 0.1:
            tp.text(cx - 96, 150, "¡OJO!", "arialblack", 24 + 3 * s, (255, 220, 90))
    elif k == 1:
        P.figura(tp, cx - 26, 350, 1.0, (240, 240, 244), pelo=(70, 44, 32), brazos=(150, 118), codos=(20, 30), boca=-0.8, falda=None, largo=False, pant=(50, 60, 110), borde=B)
        v_ = 3 * math.sin(t * 40) * max(0, 1 - (t - TT["p"]) if TT else 0.4)
        guitar(tp, cx + 46 + v_, 226, 0.26, 4, "electrica")
        x, y = cx + 54, 118
        P.rayos(tp, x, y + 6, 16, 46, 12, (255, 220, 90), t, 7)
        for i in range(9):
            an = -0.2 + i * 0.42
            u = (t * 0.8 + i * 0.11) % 1
            q = P.giro(x + 90 * u * math.cos(an), y + 10 + 130 * u * u + 20 * u * math.sin(an), 1, 300 * u + i * 40)
            tp.poly([q(-6, -4), q(7, -2), q(2, 6)], fill=(222, 170, 100) if i % 2 else (214, 184, 140), outline=B, w=2)
        for d in (-1, 1):
            tp.line([(x, 116), (x + d * 14, 104), (x + d * 26, 110), (x + d * 42, 96)], 4, B)
    else:
        c = (t * 1.1) % 1
        h = smooth(c / 0.55) if c < 0.55 else 1 - smooth(min(1, (c - 0.55) / 0.16))
        _, ma = P.figura(tp, cx - 40, 350, 1.0, (240, 240, 244), pelo=(70, 44, 32), brazos=(60, 58 + 74 * h), codos=(30, 0), boca=0.9, falda=None, largo=False, pant=(50, 60, 110), borde=B)
        for i, (x, y, an, col) in enumerate(((150, 338, 20, (214, 40, 57)), (292, 342, -30, (214, 40, 57)), (330, 334, 60, (222, 170, 100)), (188, 344, 100, (222, 170, 100)), (356, 346, 10, (240, 240, 240)))):
            j = 5 * abs(math.sin(t * 7 + i))
            q = P.giro(x, y - j, 1, an + 8 * math.sin(t * 7 + i))
            tp.poly([q(-19, -8), q(12, -13), q(21, 4), q(-8, 12)], fill=col, outline=B, w=3)
        z = P.giro(ma[0], ma[1], 0.72, -(4 + 150 * h))
        tp.poly([z(-6, -8), z(6, -8), z(5, 92), z(-5, 92)], fill=(222, 170, 100), outline=B, w=3)
        tp.poly(P.suave([z(-26, 86), z(-34, 112), z(-12, 134), z(20, 128), z(32, 104), z(18, 84)]), fill=(214, 40, 57), outline=B, w=4)
        for i in range(4):
            tp.line([z(-4 + i * 2.6, 90), z(-20 + i * 14 + 5 * math.sin(t * 9 + i), 40 - i * 6)], 1.8, (250, 240, 220))
        if c > 0.66:
            P.rayos(tp, *z(0, 104), 27, 38, 10, (255, 220, 90), t, 6)


SPEC = P.spec(
    557, "rojo", "rock", ['TODO EMPEZÓ', 'POR UN TECHO', 'DEMASIADO BAJO'], 'sesenta', 'techo', '¡CRAC!',
    fondos=[(None, 83), ('levanto', 96), ('semana', 91)],
    poses=[(None, 'señala'), ('techo', 'susto'), ('sesenta', 'explica'), ('partio', 'susto'), ('pedazos', 'festeja'), ('romperias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('sesenta', 'levanto', 'THE WHO, EN UN PUB', 'DE LONDRES, 1964'), ('levanto', 'Algunos', 'SE PARTIÓ CONTRA', 'EL TECHO'), ('Algunos', 'Vos romperias', '¡Y LA TERMINÓ', 'DE ROMPER!')],
    preg=('Vos romperias', '¿Vos romperías', 'la tuya?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'l': 'levanto', 'p': 'partio', 'r': 'rieron'})
