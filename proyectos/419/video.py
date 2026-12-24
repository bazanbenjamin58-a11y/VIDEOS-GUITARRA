"""419 El concierto para 2.292 plantas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=419, nombre='El concierto para 2.292 plantas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 66),
           texto='¡El teatro estaba lleno, y el público eran plantas! En junio de dos mil veinte, el Liceu de Barcelona reabrió con un cuarteto de cuerdas… ¡para más de dos mil macetas! Una en cada butaca. Después las regalaron al personal de salud. ¿Qué tema le pondrías a tu planta?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "PÚBLICO VERDE", AC)
    B = (40, 22, 24)
    tp.rect(28, 80, 452, 362, fill=(92, 26, 34))
    tp.rect(28, 80, 452, 172, fill=(255, 224, 160))
    for d in (0, 1):
        for i in range(4):
            x = 34 + i * 13 if d == 0 else 446 - i * 13
            tp.line([(x, 80), (x + (3 if d == 0 else -3) * math.sin(t + i), 172)], 13, (190, 40, 50) if i % 2 else (160, 28, 40))
    tp.rect(28, 168, 452, 182, fill=(196, 140, 70), outline=B, w=3)
    for j, x in enumerate((134, 200, 280, 346)):
        P.monigote(tp, x, 170, 0.56, (40, 40, 52), pelo=((60, 40, 30), (200, 150, 80), (30, 26, 30), (130, 70, 40))[j], brazos=(60, 74))
        m = 7 * math.sin(t * 5 + j)
        s = 1 if j < 3 else 1.5
        f = P.giro(x + 13, 130 if j < 3 else 138, 0.62 * s, -28 if j < 3 else -6)
        tp.poly(P.suave([f(-20, -9), f(-8, -7), (f(0, -5)), f(8, -8), f(20, -10), f(24, 0), f(20, 10), f(8, 8), f(0, 5), f(-8, 7), f(-20, 9), f(-25, 0)]), fill=(186, 96, 44), outline=B, w=2)
        tp.line([f(22, 0), f(46, 0)], 4, B)
        tp.line([(x - 8 + m, 118 if j < 3 else 134), (x + 34 + m, 142 if j < 3 else 146)], 2.4, (250, 246, 236))
    P.notas(tp, t, 96, 384, 126, 92, 4, (200, 60, 50), 0.42)
    for r, (y, s, n) in enumerate(((232, 0.72, 7), (290, 0.9, 6), (358, 1.1, 5))):
        for i in range(n):
            x = 240 + (i - (n - 1) / 2) * 68 * s * (1.1 if r else 1.06)
            if not 28 + 24 * s < x < 452 - 24 * s:
                continue
            tp.rect(x - 27 * s, y - 42 * s, x + 27 * s, y, fill=(214, 50, 60), outline=B, w=3, r=9 * s)
            tp.poly([(x - 15 * s, y - 36 * s), (x + 15 * s, y - 36 * s), (x + 11 * s, y - 10 * s), (x - 11 * s, y - 10 * s)], fill=(222, 130, 70), outline=B, w=3)
            v = 6 * s * math.sin(t * 2.6 + r + i * 0.5)
            tipo = (i * 3 + r * 2) % 3
            y1 = y - 36 * s
            if tipo == 0:
                for a in (-52, -26, 0, 26, 52):
                    q = math.radians(a - 90) + v * 0.02
                    xe, ye = x + 32 * s * math.cos(q) + v * 0.5, y1 + 32 * s * math.sin(q)
                    n0 = (-math.sin(q) * 6 * s, math.cos(q) * 6 * s)
                    xm, ym = (x + xe) / 2, (y1 + ye) / 2
                    tp.poly([(x, y1), (xm + n0[0], ym + n0[1]), (xe, ye), (xm - n0[0], ym - n0[1])], fill=(90, 190, 90) if a % 52 else (60, 150, 74))
            elif tipo == 1:
                tp.line([(x, y1), (x + v * 0.4, y1 - 22 * s)], 4 * s, (60, 130, 60))
                for a, b in ((-10, -14), (10, -18), (0, -30), (-12, -28), (12, -30)):
                    tp.circle(x + a * s + v * 0.6, y1 + b * s, 9 * s, fill=(120, 206, 90) if a > 0 else (80, 176, 80))
            else:
                tp.rect(x - 8 * s, y1 - 30 * s, x + 8 * s, y1 + 2, fill=(70, 160, 96), outline=(30, 90, 56), w=2, r=8 * s)
                for d in (-1, 1):
                    tp.line([(x + d * 7 * s, y1 - 10 * s), (x + d * 16 * s, y1 - 12 * s), (x + d * 16 * s, y1 - 22 * s)], 6 * s, (70, 160, 96))
                tp.circle(x, y1 - 32 * s, 5 * s, fill=(255, 130, 170))


SPEC = P.spec(
    419, "verde", "vals", ['TEATRO LLENO…', '¡Y EL PÚBLICO', 'ERAN PLANTAS!'], 'junio', 'plantas', '¡PLANTAS!',
    fondos=[(None, 91), ('macetas', 156), ('regalaron', 121)],
    poses=[(None, 'señala'), ('plantas', 'susto'), ('junio', 'explica'), ('macetas', 'festeja'), ('regalaron', 'explica'), ('Que tema', 'señala')],
    dibujo=dibujo,
    tarjetas=[('junio', 'macetas', 'LICEU DE BARCELONA,', 'JUNIO DE 2020'), ('macetas', 'regalaron', '2.292 PLANTAS:', 'UNA POR BUTACA'), ('regalaron', 'Que tema', 'DESPUÉS, PARA EL', 'PERSONAL DE SALUD')],
    preg=('Que tema', '¿Qué tema le', 'pondrías?'),
    lado='der', transicion='fundido', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
