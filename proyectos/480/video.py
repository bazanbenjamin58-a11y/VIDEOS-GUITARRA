"""480 El aparatito que vuelve violín a tu guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=480, nombre='El aparatito que vuelve violín a tu guitarra', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 66),
           texto='¡Este aparatito hace que tu nota no se termine nunca! Se llama E-Bow, y lo inventó Greg Heet. No toca la cuerda: la mueve con un imán, como un arco invisible. Por eso suena como un violín. ¡Una banda, R.E.M., hasta lo puso en un título! ¿Lo probarías?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "SIN TOCARLA", AC, m=43)
    B = (14, 18, 34)
    tp.rect(34, 82, 446, 360, fill=(26, 34, 70))
    x0 = 150 + 110 * (0.5 + 0.5 * math.sin(t * 0.9))
    tp.rect(34, 206, 446, 324, fill=(120, 76, 50), outline=B, w=4)
    for i in range(5):
        x = 60 + i * 92
        tp.rect(x, 206, x + 7, 324, fill=(214, 220, 230), outline=B, w=2)
        if i in (1, 3):
            tp.circle(x - 42, 266, 9, fill=(240, 240, 244), outline=B, w=2)
    cu = 3
    for i in range(6):
        y = 222 + i * 18
        if i == cu:
            a = 7
            pts = [(38 + k * 6.8, y + a * math.sin(math.pi * k / 60) * math.sin(t * 46) * (1 if k % 2 else 0.86)) for k in range(61)]
            tp.line(pts, 8, (20, 90, 130))
            tp.line(pts, 4, AC)
        else:
            tp.line([(36, y), (444, y)], 2 + i * 0.4, (200, 206, 216))
    y = 222 + cu * 18
    for k in range(3):
        u = (t * 1.6 + k / 3) % 1
        r = 14 + 34 * u
        tp.arc(x0, y - 16, r, 30, 150, 4, P.lerp3(AC, (120, 76, 50), u))
    tp.poly([(x0 - 62, y - 96), (x0 + 56, y - 104), (x0 + 72, y - 86), (x0 + 66, y - 30), (x0 + 40, y - 16), (x0 - 44, y - 14), (x0 - 70, y - 30), (x0 - 72, y - 76)], fill=(206, 214, 228), outline=B, w=5)
    tp.line([(x0 - 54, y - 82), (x0 + 50, y - 89)], 6, (246, 250, 255))
    tp.rect(x0 - 52, y - 34, x0 + 50, y - 17, fill=(70, 78, 100), outline=B, w=3, r=5)
    b = 0.5 + 0.5 * math.sin(t * 5)
    tp.circle(x0 + 44, y - 58, 10, fill=P.lerp3((60, 110, 230), (190, 230, 255), b), outline=B, w=3)
    tp.text(x0 - 10, y - 56, "E-BOW", "arialblack", 23, B)
    for d, col in ((-26, (230, 70, 70)), (22, (70, 120, 230))):
        tp.rect(x0 + d - 12, y - 32, x0 + d + 12, y - 19, fill=col)
    vx, vy = 92, 152
    e = 0.70 + 0.02 * math.sin(t * 4)
    z = P.giro(vx, vy, e, 24)
    tp.line([z(0, -30), z(0, -84)], 12, B)
    tp.line([z(0, -30), z(0, -82)], 6, (110, 64, 36))
    tp.circle(*z(4, -88), 7, fill=(206, 116, 56), outline=B, w=3)
    tp.poly(P.suave([z(-20, -40), z(-30, -18), z(-16, 4), z(-36, 34), z(0, 62), z(36, 34), z(16, 4), z(30, -18), z(20, -40)]), fill=(206, 116, 56), outline=B, w=4)
    tp.line([z(0, 40), z(0, -78)], 2, (240, 230, 206))
    q = 14 * math.sin(t * 4)
    tp.line([z(-54 + q, 12), z(54 + q, -6)], 4, (250, 240, 214))
    P.notas(tp, t, 330, 430, 190, 104, 4, AC, 0.75)
    tp.rect(150, 334, 330, 356, fill=(16, 22, 48), r=5)
    L = 170
    tp.rect(155, 339, 155 + L, 351, fill=(50, 70, 110), r=3)
    tp.rect(155, 339, 155 + L * min(1, (t % 6) / 5.4), 351, fill=AC, r=3)


SPEC = P.spec(
    480, "cian", "rock", ['TU GUITARRA', 'PUEDE SONAR', 'COMO UN VIOLÍN'], 'llama', 'nunca', '¡INFINITA!',
    fondos=[(None, 99), ('iman', 87), ('banda', 103)],
    poses=[(None, 'señala'), ('nunca', 'susto'), ('llama', 'explica'), ('iman', 'explica'), ('violin', 'festeja'), ('probarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('llama', 'No toca', 'E-BOW, DE GREG HEET,', 'A LA VENTA EN 1976'), ('No toca', 'Por eso', 'UN IMÁN MUEVE', 'LA CUERDA'), ('Por eso', 'probarias', 'SUENA COMO', 'UN VIOLÍN')],
    preg=('probarias', '¿Lo probarías', 'en la tuya?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
