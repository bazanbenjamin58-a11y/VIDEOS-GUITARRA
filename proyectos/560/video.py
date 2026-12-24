"""560 La música del Chavo es de Beethoven."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=560, nombre='La música del Chavo es de Beethoven', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 70),
           texto='¡La música del Chavo del ocho es de Beethoven! Es una marcha turca que escribió hace más de doscientos años. En mil novecientos setenta, el francés Jean-Jacques Perrey la tocó con un sintetizador, y la llamó El elefante nunca olvida. El programa la usó sin permiso, ¡y años después hubo que pagar! ¿La estás tarareando?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("x", "y"), 2.2)
    B = (56, 32, 24)
    P.tit(tp, w, ("¿QUIÉN ESTÁ AHÍ?", "EL ELEFANTE…", "¡A PAGAR!")[k], AC, m=42)
    tp.rect(28, 82, 452, 360, fill=((250, 214, 160), (196, 226, 236), (236, 206, 176))[k])
    if k == 0:
        tp.rect(28, 316, 452, 360, fill=(206, 170, 126))
        for i in range(6):
            tp.rect(28 + i * 71, 96, 28 + i * 71 + 66, 124, fill=(236, 190, 130))
        u = ida = P.ida_vuelta(t * 1.3)
        y = 236 - 62 * u
        x = 240
        tp.poly(P.suave([(x - 54, y + 60), (x - 50, y + 8), (x, y - 4), (x + 50, y + 8), (x + 54, y + 60)]), fill=(70, 74, 110), outline=B, w=4)
        tp.poly([(x - 20, y + 10), (x + 20, y + 10), (x + 12, y + 44), (x - 12, y + 44)], fill=WHITE, outline=B, w=3)
        for i in range(12):
            an = math.pi * (0.92 + i * 0.106)
            tp.circle(x + 47 * math.cos(an), y - 40 + 40 * math.sin(an) + 3 * math.sin(t * 5 + i), 19, fill=(140, 128, 122), outline=B, w=2)
        tp.ellipse(x - 38, y - 72, x + 38, y + 14, fill=(240, 200, 166), outline=B, w=4)
        tp.poly(P.suave([(x - 38, y - 44), (x - 20, y - 62), (x, y - 52), (x + 20, y - 62), (x + 38, y - 44), (x + 30, y - 78), (x, y - 86), (x - 30, y - 78)]), fill=(140, 128, 122))
        for d in (-1, 1):
            tp.line([(x + d * 7, y - 32), (x + d * 24, y - 41)], 6, (100, 90, 86))
            tp.circle(x + d * 14, y - 24, 4.5, fill=B)
        tp.line([(x - 9, y - 1), (x + 9, y - 1)], 4, (170, 80, 70))
        tp.poly(P.suave([(x - 78, 230), (x - 92, 292), (x - 74, 354), (x + 74, 354), (x + 92, 292), (x + 78, 230)]), fill=(186, 118, 66), outline=B, w=5)
        for i in range(1, 6):
            xx = x - 78 + i * 26
            tp.line([(xx, 232), (xx + (xx - x) * 0.14, 292), (xx - (xx - x) * 0.02, 352)], 3, (146, 86, 48))
        for yy, g in ((256, 84), (330, 82)):
            tp.line([(x - g, yy), (x + g, yy)], 13, B)
            tp.line([(x - g, yy), (x + g, yy)], 7, (150, 156, 168))
        P.notas(tp, t, 50, 130, 130, 300, 3, (214, 70, 50), 1.1)
        P.notas(tp, t + 1.4, 356, 436, 130, 300, 3, (214, 70, 50), 1.1)
    elif k == 1:
        tp.rect(28, 322, 452, 360, fill=(150, 190, 160))
        s = math.sin(t * 5)
        G = (150, 160, 178)
        x, y = 144, 236
        for dx in (-46, -16, 20, 48):
            tp.rect(x + dx - 13, y + 36, x + dx + 13, y + 104 - (5 * abs(s) if dx in (-46, 20) else 0), fill=G, outline=B, w=4, r=6)
        tp.ellipse(x - 76, y - 52, x + 68, y + 66, fill=G, outline=B, w=5)
        tp.circle(x + 64, y - 42, 42, fill=G, outline=B, w=5)
        tp.poly(P.suave([(x + 44, y - 72), (x + 6, y - 84), (x - 8, y - 40 + 5 * s), (x + 18, y - 4), (x + 44, y - 18)]), fill=(176, 184, 200), outline=B, w=4)
        tp.line([(x + 98, y - 30), (x + 118, y + 4), (x + 128, y + 34 + 6 * s)], 25, B)
        tp.line([(x + 98, y - 30), (x + 118, y + 4), (x + 128, y + 33 + 6 * s)], 17, G)
        tp.circle(x + 76, y - 50, 5, fill=B)
        tp.arc(x + 76, y - 24, 11, 20, 130, 3, B)
        tp.rect(258, 262, 442, 324, fill=(60, 56, 70), outline=B, w=5, r=6)
        for i in range(11):
            tp.rect(266 + i * 15.6, 290, 280 + i * 15.6, 320, fill=(255, 210, 90) if i == int(t * 6) % 11 else WHITE, outline=B, w=2)
        tp.rect(270, 134, 442, 262, fill=(110, 74, 56), outline=B, w=5, r=6)
        for r in range(3):
            for i in range(5):
                a = t * (1 + i * 0.3) + r
                cx_, cy_ = 290 + i * 33, 156 + r * 28
                tp.circle(cx_, cy_, 9, fill=(230, 226, 214), outline=B, w=2)
                tp.line([(cx_, cy_), (cx_ + 8 * math.cos(a), cy_ + 8 * math.sin(a))], 2.5, B)
        for i, col in enumerate(((230, 80, 70), (70, 150, 210), (250, 200, 80))):
            xa, xb = 290 + i * 33, 356 + i * 33
            tp.line([(xa + (xb - xa) * j / 10, 236 + 24 * math.sin(math.pi * j / 10)) for j in range(11)], 5, col)
        tp.text(356, 112, "MOOG, 1970", "arialblack", 20, B)
        P.notas(tp, t, 200, 262, 180, 116, 2, (214, 70, 50), 0.9)
    else:
        tp.rect(28, 316, 452, 360, fill=(150, 92, 56), outline=B, w=4)
        c = (t * 0.9) % 1
        h = smooth(c / 0.5) if c < 0.5 else 1 - smooth(min(1, (c - 0.5) / 0.14))
        z = P.giro(150, 306, 1.1, 8 - 52 * h)
        tp.rect(48, 292, 208, 318, fill=(110, 64, 40), outline=B, w=4, r=6)
        tp.line([z(0, -8), z(112, -8)], 17, B)
        tp.line([z(0, -8), z(112, -8)], 10, (196, 130, 76))
        tp.poly([z(-34, -44), z(16, -44), z(16, 18), z(-34, 18)], fill=(170, 100, 58), outline=B, w=5)
        for g in (-26, 8):
            tp.line([z(g, -43), z(g, 17)], 5, (250, 206, 100))
        if c > 0.62:
            P.rayos(tp, 138, 288, 60, 78, 12, (230, 80, 60), 0, 7)
        zz = P.giro(344, 208, 1, 4 + 2 * math.sin(t * 2))
        tp.poly([zz(-88, -108), zz(88, -108), zz(88, 104), zz(-88, 104)], fill=(255, 250, 236), outline=B, w=5)
        tp.text(*zz(0, -80), "CUENTA", "arialblack", 26, B)
        for i, l in enumerate(("MÚSICA:", "BEETHOVEN", "VERSIÓN:", "PERREY")):
            tp.text(*zz(0, -46 + i * 25), l, "arialblack", 14 if i % 2 == 0 else 18, (150, 120, 100) if i % 2 == 0 else B)
        zq = P.giro(*zz(0, 72), 1, -8)
        tp.poly([zq(-74, -20), zq(74, -20), zq(74, 20), zq(-74, 20)], fill=(255, 250, 236), outline=(206, 50, 40), w=5)
        tp.text(*zq(0, 0), "DEBÉS $$$", "arialblack", 22, (206, 50, 40))


SPEC = P.spec(
    560, "naranja", "pop", ['LA MÚSICA DEL', 'CHAVO ES DE', 'BEETHOVEN'], 'marcha', 'Beethoven', '¿¡BEETHOVEN!?',
    fondos=[(None, 120), ('setenta', 87), ('programa', 112)],
    poses=[(None, 'señala'), ('Beethoven', 'susto'), ('marcha', 'explica'), ('sintetizador', 'explica'), ('pagar', 'festeja'), ('tarareando', 'señala')],
    dibujo=dibujo,
    tarjetas=[('marcha', 'setenta', 'MARCHA TURCA, DE', 'LUDWIG VAN BEETHOVEN'), ('setenta', 'programa', 'PERREY, 1970: CON', 'UN SINTETIZADOR'), ('programa', 'La estas', 'LA USARON…', '¡SIN PERMISO!')],
    preg=('La estas', '¿La estás', 'tarareando?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'sintetizador', 'y': 'sin permiso'})
