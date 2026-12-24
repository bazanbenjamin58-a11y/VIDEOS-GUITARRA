"""451 La percusionista que escucha con los pies."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=451, nombre='La percusionista que escucha con los pies', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 66),
           texto='¡No escucha, y es una de las mejores percusionistas del mundo! Evelyn Glennie perdió la audición a los doce años. Toca descalza, para sentir las vibraciones en los pies. En la academia de Londres primero la rechazaron… ¡y terminó ganando un Grammy! ¿Probaste sentir así tu guitarra?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "OÍDOS EN LOS PIES", AC, m=39)
    B, piel = (30, 44, 40), (246, 212, 184)
    tp.rect(28, 80, 452, 362, fill=(226, 244, 226))
    tp.rect(28, 330, 452, 362, fill=(190, 140, 90))
    tp.line([(28, 330), (452, 330)], 4, B)
    b = t * 4.4
    f = b % 1
    s = int(b)
    nota = (0, 3, 5, 2, 7, 4, 6, 1)[s % 8]
    x = 240 + 10 * math.sin(t * 2.2)
    for d in (-1, 1):
        L = [(x + d * 9, 252), (x + d * 15, 292), (x + d * 13, 322)]
        tp.line(L, 17, B)
        tp.line(L, 11, (70, 60, 110))
        tp.ellipse(x + d * 16 - 14, 317, x + d * 16 + 14, 331, fill=piel, outline=B, w=3)
        for j in range(4):
            tp.circle(x + d * 16 - 8 + j * 5.4, 330, 3, fill=piel, outline=B, w=1.6)
    for j in range(4):
        u = (t * 1.3 + j / 4) % 1
        c = P.lerp3((250, 150, 40), (190, 140, 90), u)
        for d in (-1, 1):
            tp.arc(x, 346, 40 + 130 * u, 176 if d < 0 else -4, 184 if d < 0 else 4, 5, c)
    for j in range(5):
        u = (t * 0.9 + j / 5) % 1
        y = 322 - 170 * u
        r = 26 + 12 * math.sin(u * math.pi)
        tp.arc(x, y, r, 200, 340, 4, P.lerp3((250, 150, 40), (226, 244, 226), 0.15 + 0.75 * u))
    tp.poly(P.suave([(x - 24, 172), (x + 24, 172), (x + 32, 262), (x - 32, 262)], 4), fill=(70, 60, 110), outline=B, w=4)
    y = 136 + 2 * math.sin(t * 4)
    tp.poly(P.suave([(x - 27, y + 34), (x - 34, y - 4), (x - 20, y - 30), (x + 20, y - 30), (x + 34, y - 4), (x + 27, y + 34), (x, y + 24)]), fill=(196, 120, 60), outline=B, w=4)
    tp.circle(x, y, 23, fill=piel, outline=B, w=3)
    tp.poly(P.suave([(x - 23, y - 2), (x - 14, y - 22), (x + 14, y - 22), (x + 23, y - 2), (x, y - 12)]), fill=(196, 120, 60))
    for d in (-8, 8):
        tp.arc(x + d, y + 3, 5, 20, 160, 3, B)
    tp.arc(x, y + 9, 7, 15, 165, 3, (200, 60, 70))
    for i in range(8):
        bx = 74 + i * 47.4
        h = 60 - i * 4
        on = i == nota and f < 0.7
        dy = 4 * math.sin(t * 60) * (1 - f) if on else 0
        c = P.lerp3((176, 96, 50), (255, 206, 80), (1 - f) if on else 0)
        tp.rect(bx - 20, 244 + i * 2 + dy, bx + 20, 244 + i * 2 + 20 + dy, fill=c, outline=B, w=3, r=4)
        tp.rect(bx - 9, 268 + i * 2, bx + 9, 268 + i * 2 + h * 0.62, fill=(220, 224, 232), outline=B, w=3, r=5)
        if on:
            P.nota(tp, bx, 232 - 50 * f, 0.9 * (1 - f * 0.5), (240, 120, 30))
    tp.line([(46, 262), (434, 276)], 5, B)
    for i, d in enumerate((-1, 1)):
        act = (s + i) % 2 == 0
        tx = 74 + (nota if act else (0, 3, 5, 2, 7, 4, 6, 1)[(s + 1) % 8]) * 47.4
        ty = 240 - (0 if act and f < 0.25 else 34)
        sh = (x + d * 22, 186)
        ha = (sh[0] + (tx - sh[0]) * 0.55, ty - 34)
        tp.line([sh, (sh[0] + d * 14, 214), ha], 14, B)
        tp.line([sh, (sh[0] + d * 14, 214), ha], 9, piel)
        tp.line([ha, (tx, ty)], 5, B)
        tp.circle(tx, ty, 9, fill=(226, 60, 70), outline=B, w=3)
        tp.circle(*ha, 7, fill=piel, outline=B, w=2)


SPEC = P.spec(
    451, "verde", "folk", ['NO ESCUCHA, Y', 'ES LA MEJOR EN', 'PERCUSIÓN'], 'Evelyn', 'escucha', '¡NO ESCUCHA!',
    fondos=[(None, 91), ('descalza', 121), ('Londres', 107)],
    poses=[(None, 'señala'), ('escucha', 'susto'), ('Evelyn', 'explica'), ('descalza', 'explica'), ('Grammy', 'festeja'), ('Probaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Evelyn', 'descalza', 'EVELYN GLENNIE,', 'ESCOCESA'), ('descalza', 'Londres', 'TOCA DESCALZA PARA', 'SENTIR EL SONIDO'), ('Londres', 'Probaste', 'LA RECHAZARON…', '¡Y GANÓ UN GRAMMY!')],
    preg=('Probaste', '¿Probaste', 'sentirla así?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
