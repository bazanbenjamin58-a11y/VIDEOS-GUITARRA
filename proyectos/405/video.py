"""405 La traba que salvó a la palanca."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=405, nombre='La traba que salvó a la palanca', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 66),
           texto='¿La palanca te desafina la guitarra? A Floyd Rose también. Tocaba en una banda, usaba la palanca a lo Hendrix, y terminaba desafinado. Su idea fue simple: ¡trabar las cuerdas en las dos puntas! Si no se mueven, no se desafinan. ¿Te animás a cambiarle las cuerdas?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "DOBLE TRABA", AC)
    B = (10, 12, 18)
    s = math.sin(t * 9) * (1 if t % 3 < 1.7 else 0)
    cx, cy = 240, 172
    tp.poly([(cx + 84 * math.cos(math.radians(a)), cy + 84 * math.sin(math.radians(a))) for a in range(-160, -19, 5)] + [(cx + 20, cy), (cx - 20, cy)], fill=(40, 46, 62), outline=(90, 100, 126), w=4)
    for a in range(-150, -29, 20):
        q = math.radians(a)
        tp.line([(cx + 64 * math.cos(q), cy + 64 * math.sin(q)), (cx + 76 * math.cos(q), cy + 76 * math.sin(q))], 4, (80, 230, 120) if a == -90 else (150, 160, 184))
    q = math.radians(-90 + 40 * s)
    ok = abs(s) < 0.15
    tp.line([(cx, cy - 4), (cx + 68 * math.cos(q), cy + 68 * math.sin(q))], 5, (80, 230, 120) if ok else (255, 120, 80))
    tp.circle(cx, cy - 4, 8, fill=WHITE)
    tp.rect(28, 212, 452, 310, fill=(112, 66, 40))
    tp.rect(28, 212, 452, 218, fill=(150, 96, 60))
    for i in range(7):
        x = 134 + i * 34
        tp.line([(x, 212), (x, 310)], 5, (206, 212, 224))
    for j in range(6):
        y = 224 + j * 15
        a = 5 * s
        tp.line([(34, y), (92, y)] + [(92 + 254 * k / 24, y + a * math.sin(k * math.pi / 24) * math.sin(k + t * 40)) for k in range(25)] + [(352, y)], 3 + (5 - j) * 0.3 if j < 5 else 3, (236, 240, 250))
    for x0, x1 in ((60, 108), (342, 420)):
        for j in range(3):
            y = 216 + j * 31
            tp.rect(x0, y, x1, y + 28, fill=(30, 34, 46), outline=AC, w=4, r=5)
            tp.circle((x0 + x1) / 2, y + 14, 8, fill=(190, 198, 214))
            tp.poly([((x0 + x1) / 2 + 5 * math.cos(k * math.pi / 3), y + 14 + 5 * math.sin(k * math.pi / 3)) for k in range(6)], fill=B)
    f = P.giro(404, 300, 1, 10 * s)
    tp.line([f(0, 0), f(-20, 22), f(-116, 40)], 13, B)
    tp.line([f(0, 0), f(-20, 22), f(-116, 40)], 7, (224, 230, 242))
    tp.circle(*f(-116, 40), 10, fill=WHITE)
    for x in (84, 440):
        tp.rect(x - 15, 178, x + 15, 200, fill=(255, 208, 80), outline=B, w=3, r=4) if x < 200 else None
    tp.arc(84, 178, 9, 180, 360, 5, (255, 208, 80))
    tp.rect(367, 178, 397, 200, fill=(255, 208, 80), outline=B, w=3, r=4)
    tp.arc(382, 178, 9, 180, 360, 5, (255, 208, 80))


SPEC = P.spec(
    405, "cian", "rock", ['SI LA PALANCA', 'TE DESAFINA, HAY', 'UNA SOLUCIÓN'], 'Floyd', 'desafina', '¡DESAFINADA!',
    fondos=[(None, 103), ('idea', 111), ('mueven', 88)],
    poses=[(None, 'señala'), ('desafina', 'susto'), ('Floyd', 'explica'), ('idea', 'festeja'), ('mueven', 'explica'), ('Te animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Floyd', 'idea', 'A FLOYD ROSE LE', 'PASABA LO MISMO'), ('idea', 'mueven', 'TRABÓ LAS CUERDAS', 'EN LAS DOS PUNTAS'), ('mueven', 'Te animas', 'SI NO SE MUEVEN,', 'NO SE DESAFINAN')],
    preg=('Te animas', '¿Te animás a', 'cambiarle cuerdas?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
