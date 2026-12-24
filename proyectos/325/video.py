"""325 La orquesta que se hace sopa."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=325, nombre='La orquesta que se hace sopa', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 74),
           texto='¡Esta orquesta toca con verduras, y al final hacen sopa! Es de Viena, y arrancó en mil novecientos noventa y ocho. Compran todo fresco para cada concierto: flautas de zanahoria, tambores de zapallo, trompetas de morrón. Lo que sobra va a la olla, ¡y convidan al público! ¿Qué verdura tocarías vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡QUÉ RICA BANDA!", AC)
    f = P.giro(116, 150, 1, -16 + 4 * math.sin(t * 3))
    for a in (-22, 0, 22):
        q = math.radians(180 + a)
        tp.line([f(-66, 0), f(-66 + 34 * math.cos(q), 34 * math.sin(q))], 9, (70, 160, 60))
    tp.poly([f(-70, -19), f(-52, -23), f(82, -6), f(88, 0), f(82, 6), f(-52, 23), f(-70, 19)], fill=(255, 140, 40), outline=TINTA, w=4)
    n = int(t * 5) % 4
    for i in range(4):
        tp.circle(*f(-30 + i * 25, 0), 6.5, fill=(255, 226, 170) if i == n else (120, 56, 14))
    cx, cy = 356, 164
    g = max(0, 1 - ((t * 2.4) % 1) * 5)
    for dx, rx in ((-34, 28), (34, 28), (-17, 30), (17, 30), (0, 28)):
        tp.ellipse(cx + dx - rx, cy - 44 + 4 * g, cx + dx + rx, cy + 46, fill=(240, 130, 36), outline=TINTA, w=4)
    tp.rect(cx - 7, cy - 62 + 4 * g, cx + 7, cy - 38 + 4 * g, fill=(90, 130, 50), outline=TINTA, w=3, r=3)
    b = 26 * abs(math.sin(t * 2.4 * math.pi))
    for s in (-1, 1):
        tp.line([(cx + s * 78, cy - 58 - b), (cx + s * 34, cy - 40 - b * 0.4)], 8, (110, 180, 70))
    tp.poly([(150, 262), (330, 262), (316, 350), (164, 350)], fill=(70, 78, 96), outline=TINTA, w=5)
    tp.ellipse(146, 246, 334, 280, fill=(226, 120, 40), outline=TINTA, w=5)
    for j in range(5):
        u = (t * 1.1 + j / 5) % 1
        tp.circle(178 + j * 31, 264 - 3 * u, 3 + 6 * u, outline=(255, 214, 150), w=3)
    for s in (-1, 1):
        tp.line([(240 + s * 90, 290), (240 + s * 112, 290), (240 + s * 112, 312), (240 + s * 86, 312)], 7, TINTA)
    for j, c in enumerate(((70, 170, 70), (220, 50, 60), (255, 140, 40))):
        u = (t * 0.6 + j / 3) % 1
        x = 70 + j * 20 + (200 - j * 20) * u if j != 1 else 420 - 170 * u
        y = 300 - (118 if j != 1 else 52) * math.sin(math.pi * min(1, u * 1.1)) * (1 if u < 0.9 else 0) - 30 * u
        if u < 0.88:
            q = P.giro(x, y, 1, 360 * u)
            tp.poly([q(-13, -13), q(13, -13), q(13, 13), q(-13, 13)], fill=c, outline=TINTA, w=3)


SPEC = P.spec(
    325, "verde", "pop", ['TOCAN CON', 'VERDURAS Y', 'HACEN SOPA'], 'Es de', 'sopa', '¡A LA OLLA!',
    fondos=[(None, 137), ('Compran', 91), ('Lo que', 110)],
    poses=[(None, 'señala'), ('sopa', 'susto'), ('Es de', 'explica'), ('Compran', 'explica'), ('Lo que', 'festeja'), ('Que verdura', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Es de', 'Compran', 'ORQUESTA DE VIENA,', 'DESDE 1998'), ('Compran', 'Lo que', 'FLAUTA DE ZANAHORIA,', 'TAMBOR DE ZAPALLO'), ('Lo que', 'Que verdura', 'LO QUE SOBRA', 'SE HACE SOPA')],
    preg=('Que verdura', '¿Qué verdura', 'tocarías vos?'),
    lado='izq', transicion='barrido', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
