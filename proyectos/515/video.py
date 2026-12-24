"""515 El lunar de Cielito lindo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=515, nombre='El lunar de Cielito lindo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 68),
           texto='¡El lunar de Cielito lindo habría existido de verdad! Quirino Mendoza la escribió en mil ochocientos ochenta y dos. Y cuentan que era para su esposa, que tenía un lunar junto a la boca. Más de cien años después, la canta una cancha entera: ¡ay, ay, ay, ay! ¿La cantaste alguna vez?')


def dibujo(tp, w, h, t, ki):
    k = P.paso(t, TT, "x", dur=0.4)
    B = (30, 44, 34)
    P.tit(tp, w, "¡AY, AY, AY, AY!" if k > 0.5 else "ESE LUNAR", AC, m=42)
    if k <= 0.5:
        tp.rect(28, 82, 452, 362, fill=(255, 230, 190))
        for i in range(9):
            x = 32 + i * 47
            c = ((230, 70, 110), (250, 180, 50), (70, 170, 200), (130, 190, 80))[i % 4]
            s = 3 * math.sin(t * 2.6 + i)
            tp.poly([(x, 84), (x + 42, 84), (x + 42 + s, 112), (x + 31 + s, 105), (x + 21 + s, 114), (x + 11 + s, 105), (x + s, 112)], fill=c)
        x, y = 288, 214 + 2 * math.sin(t * 2)
        pe = (44, 30, 32)
        for d in (-1, 1):
            q = 3 * math.sin(t * 2 + d)
            for i in range(6):
                tp.circle(x + d * (72 + 6 * math.sin(i * 0.8)) + q * i * 0.3, y + 4 + i * 21, 17 - i * 0.8, fill=pe, outline=B, w=3)
            tp.circle(x + d * 74 + q * 2, y + 130 - 6, 11, fill=(230, 60, 90), outline=B, w=3)
        tp.poly(P.suave([(x - 84, 360), (x - 62, y + 98), (x, y + 84), (x + 62, y + 98), (x + 84, 360)]), fill=(220, 50, 80), outline=B, w=5)
        tp.poly(P.suave([(x - 34, y + 92), (x, y + 122), (x + 34, y + 92), (x + 24, y + 78), (x - 24, y + 78)]), fill=(232, 180, 140), outline=B, w=4)
        tp.circle(x, y + 8, 74, fill=(232, 180, 140), outline=B, w=5)
        tp.poly(P.suave([(x - 77, y + 10), (x - 70, y - 48), (x, y - 78), (x + 70, y - 48), (x + 77, y + 10), (x + 52, y - 24), (x, y - 46), (x - 52, y - 24)]), fill=pe, outline=B, w=3)
        tp.line([(x, y - 74), (x, y - 46)], 3, (110, 80, 80))
        for i in range(5):
            a = i * 2 * math.pi / 5 + 0.3 * math.sin(t)
            tp.circle(x + 52 + 13 * math.cos(a), y - 50 + 13 * math.sin(a), 9, fill=(255, 120, 150), outline=B, w=2)
        tp.circle(x + 52, y - 50, 8, fill=(255, 214, 90), outline=B, w=2)
        ci = (t % 3.2) > 3.0
        for d in (-1, 1):
            if ci:
                tp.line([(x + d * 28 - 12, y + 2), (x + d * 28 + 12, y + 2)], 5, B)
            else:
                tp.ellipse(x + d * 28 - 12, y - 10, x + d * 28 + 12, y + 12, fill=WHITE, outline=B, w=3)
                tp.circle(x + d * 28, y + 2, 7, fill=(70, 44, 30))
                tp.circle(x + d * 28 + 2, y - 1, 2.4, fill=WHITE)
            tp.line([(x + d * 14, y - 20), (x + d * 28, y - 25), (x + d * 43, y - 19)], 5, pe)
            tp.circle(x + d * 46, y + 28, 10, fill=(244, 150, 130))
        tp.poly(P.suave([(x - 21, y + 42), (x - 8, y + 36), (x, y + 39), (x + 8, y + 36), (x + 21, y + 42), (x, y + 56)]), fill=(210, 40, 70), outline=B, w=3)
        lx, ly = x + 34, y + 47
        z = 1 + 0.25 * math.sin(t * 5)
        tp.circle(lx, ly, 5.4, fill=(50, 26, 22))
        P.rayos(tp, lx, ly, 11 * z + 2, 21 * z, 8, AC, t, 4)
        guitar(tp, 96, 286, 0.44, -12 + 3 * math.sin(t * 4), "acustica")
        for i in range(3):
            u = (t * 0.5 + i / 3) % 1
            P.corazon(tp, 130 + 26 * i + 7 * math.sin(u * 8), 226 - 86 * u, 9 + 5 * u, (230, 60, 90))
    else:
        tp.rect(28, 82, 452, 362, fill=(150, 206, 240))
        for f in range(5):
            y = 134 + f * 27
            tp.poly([(28, y - 8), (452, y - 8), (452, y + 22), (28, y + 22)], fill=((110, 120, 140), (126, 136, 156))[f % 2])
            for i in range(16):
                x = 42 + i * 26.4
                o = max(0, math.sin(t * 4.2 - i * 0.42))
                c = ((30, 130, 70), WHITE, (206, 40, 50))[(i + f) % 3]
                yy = y - 9 * o
                if o > 0.3:
                    for d in (-1, 1):
                        tp.line([(x + d * 6, yy + 4), (x + d * 10, yy - 12)], 4, (222, 170, 130))
                tp.rect(x - 8, yy, x + 8, yy + 18, fill=c, r=4)
                tp.circle(x, yy - 5, 6.5, fill=((232, 184, 146), (200, 146, 106))[(i * 3 + f) % 2])
        tp.rect(28, 272, 452, 362, fill=(84, 170, 84))
        for i in range(4):
            tp.rect(28 + i * 106, 272, 81 + i * 106, 362, fill=(96, 184, 94))
        tp.line([(28, 276), (452, 276)], 5, WHITE)
        tp.arc(240, 362, 60, 180, 360, 5, WHITE)
        n = int(t * 1.9) % 5
        for i in range(4):
            if i < n:
                x = 82 + i * 105
                z = 1 + 0.12 * math.sin(t * 9 + i)
                tp.rect(x - 38, 294 - 6 * (i % 2), x + 38, 344 - 6 * (i % 2), fill=WHITE, outline=B, w=4, r=14)
                tp.text(x, 319 - 6 * (i % 2), "¡AY!", "arialblack", 29 * z, AC)


SPEC = P.spec(
    515, "verde", "vals", ['EL LUNAR DE', 'CIELITO LINDO', 'EXISTIÓ'], 'Quirino', 'lunar', '¡ESE LUNAR!',
    fondos=[(None, 116), ('esposa', 142), ('cancha', 103)],
    poses=[(None, 'señala'), ('lunar', 'susto'), ('Quirino', 'explica'), ('esposa', 'explica'), ('cancha', 'festeja'), ('cantaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Quirino', 'cuentan', 'QUIRINO MENDOZA,', 'MÉXICO, 1882'), ('cuentan', 'Mas de', 'PARA SU ESPOSA,', 'SEGÚN SE CUENTA'), ('Mas de', 'cantaste', 'HOY LA CANTA', 'TODA LA CANCHA')],
    preg=('cantaste', '¿La cantaste', 'alguna vez?'),
    lado='der', transicion='persiana', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'cancha'})
