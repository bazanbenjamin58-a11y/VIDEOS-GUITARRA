"""477 La canción que suena cada Año Nuevo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=477, nombre='La canción que suena cada Año Nuevo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 66),
           texto='¡Esta canción suena cada Año Nuevo, y casi nadie sabe qué dice! Auld Lang Syne quiere decir: por los viejos tiempos. El poeta Robert Burns la anotó en mil setecientos ochenta y ocho, en Escocia, escuchando cantar a un viejito. ¿Por qué amigo vas a brindar vos esta vez?')


def dibujo(tp, w, h, t, ki):
    B = (12, 18, 34)
    c = (t % 6) / 6
    ya = c > 0.42
    P.tit(tp, w, "3… 2… 1…" if not ya else "¡FELIZ AÑO!", AC if not ya else (255, 214, 90), m=43)
    tp.rect(34, 82, 446, 360, fill=(20, 28, 66))
    for i in range(16):
        tp.circle(46 + (i * 97) % 390, 92 + (i * 53) % 120, 1.7, fill=(200, 214, 255))
    if ya:
        for k, (x, y, col) in enumerate(((92, 128, (255, 120, 130)), (384, 132, (120, 230, 255)), (318, 108, (255, 214, 90)), (150, 112, (170, 240, 140)))):
            u = ((t * 0.8 + k * 0.27) % 1)
            r = 6 + 24 * smooth(min(1, u * 1.6))
            cc = P.lerp3(col, (20, 28, 66), max(0, u - 0.5) * 1.9)
            for j in range(10):
                q = j * math.pi / 5 + k
                tp.line([(x + r * 0.5 * math.cos(q), y + r * 0.5 * math.sin(q)), (x + r * math.cos(q), y + r * math.sin(q))], 4, cc)
    x, y = 240, 172
    tp.rect(x - 70, y - 62, x + 70, 300, fill=(70, 80, 130), outline=B, w=4)
    tp.poly([(x - 78, y - 60), (x + 78, y - 60), (x, y - 88)], fill=(96, 108, 160), outline=B, w=4)
    tp.circle(x, y, 53, fill=(255, 244, 214), outline=B, w=6)
    for i in range(12):
        q = math.radians(i * 30 - 90)
        tp.line([(x + 41 * math.cos(q), y + 41 * math.sin(q)), (x + 47 * math.cos(q), y + 47 * math.sin(q))], 5 if i % 3 == 0 else 3, B)
    mi = -30 + 30 * min(1, c / 0.42) if not ya else 0
    q = math.radians(mi - 90)
    tp.line([(x, y), (x + 36 * math.cos(q), y + 36 * math.sin(q))], 6, B)
    q = math.radians(mi / 12 - 90)
    tp.line([(x, y), (x + 24 * math.cos(q), y + 24 * math.sin(q))], 8, B)
    tp.circle(x, y, 6, fill=(230, 70, 80))
    tp.rect(34, 334, 446, 360, fill=(50, 60, 110))
    b = math.sin(t * 3.4)
    ps = [70, 138, 206, 274, 342, 410]
    for k, x in enumerate(ps):
        yy = 354 - 3 * abs(math.sin(t * 3.4 + k * 0.5))
        x += 5 * b
        ro = ((230, 90, 90), (90, 190, 140), (250, 190, 70), (120, 150, 240), (230, 130, 190), (100, 200, 220))[k]
        if k < 5:
            x2 = ps[k + 1] + 5 * b
            up = 270 + 7 * math.sin(t * 6.8 + k)
            tp.line([(x + 16, yy - 58), ((x + x2) / 2, up + 34), (x2 - 16, yy - 58)], 14, B)
            tp.line([(x + 16, yy - 58), ((x + x2) / 2, up + 34)], 9, ro)
        if k > 0:
            x0 = ps[k - 1] + 5 * b
            up = 270 + 7 * math.sin(t * 6.8 + k - 1)
            tp.line([((x + x0) / 2, up + 34), (x - 16, yy - 58)], 9, ro)
    for k, x in enumerate(ps):
        yy = 354 - 3 * abs(math.sin(t * 3.4 + k * 0.5))
        x += 5 * b
        ro = ((230, 90, 90), (90, 190, 140), (250, 190, 70), (120, 150, 240), (230, 130, 190), (100, 200, 220))[k]
        pe = ((60, 40, 30), (230, 226, 220), (120, 70, 40), (40, 28, 26), (200, 150, 70), (90, 56, 40))[k]
        tp.poly(P.suave([(x - 19, yy - 66), (x + 19, yy - 66), (x + 21, yy), (x - 21, yy)], 4), fill=ro, outline=B, w=3)
        tp.circle(x, yy - 82, 18, fill=(240, 200, 166), outline=B, w=3)
        tp.poly(P.suave([(x - 19, yy - 82), (x - 14, yy - 100), (x + 14, yy - 100), (x + 19, yy - 82), (x, yy - 91)]), fill=pe)
        tp.poly([(x - 12, yy - 98), (x + 12, yy - 98), (x + 2, yy - 124)], fill=((255, 214, 90), (255, 120, 150), (120, 230, 255))[k % 3], outline=B, w=2)
        for d in (-6, 6):
            tp.circle(x + d, yy - 83, 2.4, fill=B)
        tp.ellipse(x - 5, yy - 76, x + 5, yy - 73 + 5 * abs(math.sin(t * 5 + k)), fill=(150, 50, 60))


SPEC = P.spec(
    477, "cian", "folk", ['SUENA CADA AÑO', 'NUEVO Y NADIE', 'SABE QUÉ DICE'], 'Auld', 'dice', '¡A LAS DOCE!',
    fondos=[(None, 89), ('Burns', 101), ('brindar', 128)],
    poses=[(None, 'señala'), ('dice', 'susto'), ('Auld', 'explica'), ('Burns', 'explica'), ('viejito', 'festeja'), ('Por que', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Auld', 'poeta', 'AULD LANG SYNE =', '«LOS VIEJOS TIEMPOS»'), ('poeta', 'escuchando', 'ROBERT BURNS,', 'ESCOCIA, 1788'), ('escuchando', 'Por que', 'SE LA CANTÓ', 'UN VIEJITO')],
    preg=('Por que', '¿Por quién vas', 'a brindar?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
