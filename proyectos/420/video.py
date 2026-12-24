"""420 La música que te hace gastar."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=420, nombre='La música que te hace gastar', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 66),
           texto='¡El supermercado te cambia la velocidad con la música! Un investigador, Ronald Milliman, lo probó en mil novecientos ochenta y dos: con música lenta, la gente caminaba más despacio… ¡y compraba más! Con música rápida, salía antes. La próxima vez, prestá atención. ¿Qué música suena en el tuyo?')


def dibujo(tp, w, h, t, ki):
    c, x_ = t if TT else t % 5.6, TT.get("x", 3.4)
    len_ = c < x_
    P.tit(tp, w, "MÚSICA LENTA" if len_ else "MÚSICA RÁPIDA", AC if len_ else (200, 40, 50))
    B = (54, 30, 20)
    tp.rect(28, 80, 452, 362, fill=(255, 240, 214))
    vel = 42 if len_ else 250
    s = c * 42 if len_ else x_ * 42 + (c - x_) * 250
    for r, y in enumerate((158, 224)):
        for i in range(12):
            x = 28 + (i * 44 - s * 0.7) % 528 - 50
            if 34 < x < 418:
                a = (i * 7 + r * 3) % 5
                col = ((226, 70, 60), (60, 140, 210), (90, 180, 90), (250, 190, 60), (170, 100, 200))[a]
                if a % 2:
                    tp.rect(x, y - 36, x + 28, y - 2, fill=col, outline=B, w=3, r=3)
                    tp.rect(x + 5, y - 26, x + 23, y - 14, fill=WHITE)
                else:
                    tp.rect(x + 3, y - 30, x + 25, y - 2, fill=col, outline=B, w=3, r=7)
                    tp.rect(x + 9, y - 40, x + 19, y - 28, fill=col, outline=B, w=3)
        tp.rect(28, y - 2, 452, y + 8, fill=(196, 140, 84))
    tp.rect(28, 330, 452, 362, fill=(214, 206, 196))
    for i in range(6):
        x = 28 + (i * 88 - s) % 528 - 60
        a, b = max(30, x), min(450, x + 40)
        if b > a:
            tp.line([(a, 348), (b, 348)], 4, (180, 170, 158))
    b = 2 * math.sin(t * (5 if len_ else 22))
    P.monigote(tp, 128, 354, 1.02, (70, 130, 200), brazos=(20 + 10 * b, 72))
    x0 = 178
    n = min(9, int(c / 3.2 * 9) + 1) if len_ else 2
    for i in range(n):
        a, r = i % 4, i // 4
        col = ((226, 70, 60), (90, 180, 90), (250, 190, 60), (60, 140, 210), (170, 100, 200))[i % 5]
        x, y = x0 + 40 + a * 30 + (12 if r % 2 else 0), 288 - r * 28 + b
        if i % 3 == 0:
            tp.circle(x + 6, y, 15, fill=col, outline=B, w=3)
        else:
            tp.rect(x - 9, y - 16, x + 19, y + 14, fill=col, outline=B, w=3, r=3)
    tp.line([(x0 - 8, 262 + b), (x0 + 16, 262 + b), (x0 + 34, 324 + b), (x0 + 142, 324 + b)], 7, B)
    tp.poly([(x0 + 18, 268 + b), (x0 + 172, 276 + b), (x0 + 152, 318 + b), (x0 + 32, 318 + b)], outline=B, w=6)
    for i in range(1, 6):
        tp.line([(x0 + 18 + i * 25, 270 + b), (x0 + 32 + i * 20, 316 + b)], 3, B)
    tp.line([(x0 + 26, 292 + b), (x0 + 160, 296 + b)], 3, B)
    for x in (x0 + 48, x0 + 134):
        tp.circle(x, 342, 11, fill=(60, 60, 70), outline=B, w=3)
    tp.rect(388, 84, 446, 122, fill=(60, 58, 72), outline=B, w=3, r=6)
    tp.circle(417, 103, 14 + b * 0.6, fill=(170, 174, 190), outline=(20, 20, 28), w=3)
    for j in range(3 if not len_ else 2):
        u = (t * (0.35 if len_ else 1.3) + j / 3) % 1
        P.nota(tp, 376 - 90 * u, 118 + 16 * math.sin(u * 6 + j), 0.62, P.lerp3(AC if len_ else (200, 40, 50), (255, 240, 214), u))
    tp.rect(362, 254, 450, 314, fill=WHITE, outline=B, w=4, r=8)
    tp.text(406, 271, "TOTAL", "arialblack", 15, B)
    tp.text(406, 296, "$%d" % (n * 13), "arialblack", 27, (200, 40, 50) if len_ else (40, 150, 70))


SPEC = P.spec(
    420, "naranja", "bossa", ['ESTA MÚSICA TE', 'HACE GASTAR MÁS', 'EN EL SÚPER'], 'investigador', 'musica', '¡OJO!',
    fondos=[(None, 137), ('lenta', 102), ('rapida', 134)],
    poses=[(None, 'señala'), ('musica', 'susto'), ('investigador', 'explica'), ('lenta', 'explica'), ('rapida', 'festeja'), ('Que musica', 'señala')],
    dibujo=dibujo,
    tarjetas=[('investigador', 'lenta', 'UN EXPERIMENTO', 'DE 1982'), ('lenta', 'rapida', 'MÚSICA LENTA:', 'CAMINÁS Y COMPRÁS MÁS'), ('rapida', 'Que musica', 'MÚSICA RÁPIDA:', 'SALÍS ANTES')],
    preg=('Que musica', '¿Qué suena', 'en tu súper?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Con musica rapida'})
