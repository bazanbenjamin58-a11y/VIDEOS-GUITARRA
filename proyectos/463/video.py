"""463 El primer ídolo que hizo desmayar gente."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=463, nombre='El primer ídolo que hizo desmayar gente', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 62),
           texto='¡El primer ídolo con fans que se desmayaban tocaba el piano! Franz Liszt, hace casi doscientos años. La gente se peleaba por sus guantes y sus pañuelos, y hacía pulseras con las cuerdas rotas de su piano. ¡La locura hasta tuvo nombre: lisztomanía! ¿De quién fuiste fan así vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡AAAAAH, FRANZ!", AC, m=41)
    B = (22, 14, 40)
    tp.rect(34, 82, 446, 360, fill=(74, 30, 84))
    P.rayos(tp, 240, 172, 70, 120 if False else 88, 16, (120, 60, 130), t * 0.4, 12)
    for d in (0, 1):
        for i in range(4):
            x = 42 + i * 14 if d == 0 else 438 - i * 14
            tp.line([(x, 84), (x + (5 if d == 0 else -5) * math.sin(t * 1.5 + i), 268)], 15, (200, 50, 80) if i % 2 else (160, 34, 66))
    tp.rect(34, 264, 446, 278, fill=(206, 150, 80), outline=B, w=3)
    m = 7 * math.sin(t * 7)
    x, y = 168, 172 + 0.5 * m
    tp.rect(x - 26, 246, x + 24, 256, fill=(60, 36, 40), outline=B, w=3)
    for d in (-20, 18):
        tp.line([(x + d, 256), (x + d, 266)], 5, B)
    tp.poly([(x - 26, 194), (x + 22, 194), (x + 24, 248), (x - 28, 248)], fill=(34, 32, 48), outline=B, w=4)
    tp.poly([(x - 24, 232), (x - 6, 250), (x - 24, 266), (x - 36, 262)], fill=(34, 32, 48), outline=B, w=3)
    tp.poly(P.suave([(x - 22, y - 18), (x + 4, y - 27), (x + 20, y - 16), (x + 12, y - 8), (x - 6, y - 4), (x - 10, y + 22), (x - 32 - m, y + 26), (x - 36 - m, y)]), fill=(206, 170, 120), outline=B, w=3)
    tp.circle(x + 6, y, 19, fill=(246, 212, 184), outline=B, w=3)
    tp.poly(P.suave([(x - 14, y - 8), (x - 2, y - 24), (x + 20, y - 18), (x + 24, y - 8), (x + 4, y - 9), (x - 8, y + 14), (x - 20 - m * 0.6, y + 20)]), fill=(206, 170, 120))
    tp.arc(x + 14, y + 1, 4, 200, 340, 3, B)
    tp.arc(x + 12, y + 7, 5, 20, 150, 3, B)
    for k in (0, 1):
        g = 8 * abs(math.sin(t * 9 + k * 1.6))
        L = [(x + 8, 204), (x + 30, 226), (x + 60 + 12 * k, 224 - g)]
        tp.line(L, 13, B)
        tp.line(L, 8, (34, 32, 48))
        tp.circle(x + 62 + 12 * k, 224 - g, 7, fill=(246, 212, 184), outline=B, w=2)
    tp.rect(222, 228, 256, 240, fill=WHITE, outline=B, w=3)
    tp.poly([(246, 214), (376, 206), (384, 240), (246, 242)], fill=(26, 22, 34), outline=B, w=4)
    tp.poly(P.suave([(256, 212), (272, 130), (330, 118), (388, 150), (380, 206)], 4), fill=(44, 38, 56), outline=B, w=4)
    tp.line([(300, 208), (308, 160)], 4, (206, 150, 80))
    for d in (262, 366):
        tp.line([(d, 240), (d, 264)], 7, B)
    if (t * 0.9) % 1 < 0.6:
        u = (t * 0.9) % 1 / 0.6
        p = [(330 + 5 * k + 14 * u * k / 6, 196 - 44 * u - 12 * math.sin(k * 0.7 + u * 5)) for k in range(12)]
        tp.line([(min(436, a), max(90, b_)) for a, b_ in p], 3, (255, 226, 130))
    for i in range(5):
        u = (t * 0.5 + i / 5) % 1
        xx = 66 + i * 86 + 20 * math.sin(u * 5 + i)
        yy = 300 - 180 * math.sin(math.pi * u)
        if 50 < xx < 430 and yy > 96:
            if i % 3 == 0:
                P.corazon(tp, xx, yy, 9, (255, 90, 140))
            elif i % 3 == 1:
                z = P.giro(xx, yy, 0.8, t * 200)
                tp.poly([z(-14, -12), z(14, -9), z(11, 13), z(-13, 11)], fill=WHITE, outline=B, w=2)
            else:
                z = P.giro(xx, yy, 0.8, t * 160)
                tp.line([z(0, 0), z(0, 14)], 15, B)
                tp.line([z(0, 0), z(0, 14)], 11, WHITE)
                for a in (-6, -2, 2, 6):
                    tp.line([z(a, 0), z(a * 1.3, -13)], 4, WHITE)
    for i in range(7):
        xx = 62 + i * 59
        b = 7 * abs(math.sin(t * 6 + i * 1.3))
        des = i == 5 and t % 3 > 1.2
        pl = ((90, 50, 30), (220, 170, 80), (40, 28, 30), (180, 90, 40), (70, 44, 36), (230, 190, 110), (50, 34, 40))[i]
        ro = ((240, 120, 160), (120, 190, 240), (250, 200, 90), (160, 220, 150), (240, 140, 90), (200, 160, 240), (120, 220, 210))[i]
        if des:
            z = P.giro(xx + 6, 344, 1, 62)
            tp.circle(*z(0, -22), 16, fill=(246, 212, 184), outline=B, w=3)
            tp.poly([z(-16, -6), z(16, -6), z(20, 20), z(-20, 20)], fill=ro, outline=B, w=3)
            for d in (-6, 6):
                tp.line([z(d - 3, -26), z(d + 3, -20)], 2.4, B)
                tp.line([z(d + 3, -26), z(d - 3, -20)], 2.4, B)
            continue
        for d in (-1, 1):
            tp.line([(xx + d * 12, 340 - b), (xx + d * 23, 300 - b)], 10, B)
            tp.line([(xx + d * 12, 340 - b), (xx + d * 23, 300 - b)], 6, (246, 212, 184))
        tp.poly([(xx - 19, 360), (xx - 16, 336 - b), (xx + 16, 336 - b), (xx + 19, 360)], fill=ro, outline=B, w=3)
        tp.poly(P.suave([(xx - 17, 332 - b), (xx - 18, 312 - b), (xx, 302 - b), (xx + 18, 312 - b), (xx + 17, 332 - b)]), fill=pl, outline=B, w=2)
        tp.circle(xx, 320 - b, 13, fill=pl)
        tp.circle(xx, 303 - b, 7, fill=pl, outline=B, w=2)


SPEC = P.spec(
    463, "violeta", "vals", ['TENÍA FANS QUE', 'SE DESMAYABAN…', '¡HACE 180 AÑOS!'], 'Liszt', 'desmayaban', '¡LISZTOMANÍA!',
    fondos=[(None, 91), ('panuelos', 142), ('locura', 132)],
    poses=[(None, 'señala'), ('desmayaban', 'susto'), ('Liszt', 'explica'), ('panuelos', 'explica'), ('locura', 'festeja'), ('De quien', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Liszt', 'panuelos', 'FRANZ LISZT,', 'PIANISTA HÚNGARO'), ('panuelos', 'locura', 'PULSERAS CON CUERDAS', 'ROTAS DE SU PIANO'), ('locura', 'De quien', 'LE DECÍAN', 'LISZTOMANÍA')],
    preg=('De quien', '¿De quién fuiste', 'fan así?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
