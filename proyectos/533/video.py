"""533 Faltó el bajista y ella hizo historia."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=533, nombre='Faltó el bajista y ella hizo historia', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 66),
           texto='¡Un día faltó el bajista, y ella agarró el bajo! Carol Kaye era guitarrista de sesión en Los Ángeles. En mil novecientos sesenta y tres la pusieron a cubrir ese hueco, y no lo soltó más. Se calcula que grabó unas diez mil sesiones: ¡seguro la escuchaste sin saberlo! ¿Qué instrumento te tocó de casualidad?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("cub", "mil"), 1.8)
    B = (22, 12, 40)
    P.tit(tp, w, ("¿Y EL BAJISTA?", "¡LO TOCA ELLA!", "10.000 SESIONES")[k], COLOR, m=(42, 42, 37)[k])
    tp.rect(34, 82, 446, 360, fill=(48, 34, 84))
    for f in range(4):
        for i in range(10):
            x, y = 40 + i * 41, 88 + f * 40
            tp.poly([(x, y + 36), (x + 19, y + 2), (x + 38, y + 36)], fill=(58, 42, 98) if (i + f) % 2 else (54, 38, 92))
    tp.rect(34, 326, 446, 360, fill=(110, 70, 66))
    s = math.sin(t * 6)

    def bajo(x, y, e, a):
        f = P.giro(x, y, e, a)
        tp.line([f(40, 0), f(196, 0)], 22 * e, B)
        tp.line([f(40, 0), f(194, 0)], 14 * e, (196, 140, 84))
        for i in range(7):
            tp.line([f(66 + i * 19, -7), f(66 + i * 19, 7)], 2.4 * e, (230, 230, 236))
        tp.poly(P.suave([f(194, -14), f(236, -22), f(240, 8), f(196, 14)]), fill=(196, 140, 84), outline=B, w=4)
        for i in range(4):
            tp.circle(*f(202 + i * 11, -22), 5 * e, fill=(230, 230, 236), outline=B, w=2)
        tp.poly(P.suave([f(-78, -4), f(-70, -44), f(-24, -40), f(18, -50), f(62, -40), f(44, -14), f(44, 14), f(74, 44), f(20, 42), f(-24, 40), f(-66, 46)]), fill=(250, 176, 70), outline=B, w=5)
        tp.poly(P.suave([f(-30, -26), f(22, -28), f(36, -6), f(36, 10), f(10, 28), f(-34, 24)]), fill=(250, 244, 230), outline=B, w=3)
        tp.rect(f(-2, 0)[0] - 7, f(-2, 0)[1] - 13, f(-2, 0)[0] + 7, f(-2, 0)[1] + 13, fill=(50, 44, 60), outline=B, w=2)
        for i in range(4):
            am = 2.4 * math.sin(t * 40 + i) if k else 0
            tp.line([f(-56, -8 + i * 5.4), f(60, -7 + i * 4.8 + am), f(200, -6 + i * 4)], 2, (240, 240, 246))
        return f
    if k == 0:
        # banqueta vacía con el bajo solo
        tp.poly([(196, 90), (284, 90), (344, 340), (136, 340)], fill=(72, 54, 116))
        tp.ellipse(186, 262, 294, 284, fill=(170, 60, 90), outline=B, w=4)
        for d in (-1, 1):
            tp.line([(240 + d * 38, 280), (240 + d * 50, 344)], 7, B)
        tp.line([(206, 316), (274, 316)], 6, B)
        bajo(198, 274, 0.78, -56)
        q = 1 + 0.07 * math.sin(t * 6)
        for i, x in enumerate((92, 388)):
            tp.text(x, 176 + 5 * math.sin(t * 4 + i * 2), "?", "arialblack", 84 * q, COLOR)
        for i, x in enumerate((92, 388)):
            tp.rect(x - 34, 262, x + 34, 344, fill=(40, 28, 62), outline=B, w=4, r=6)
            tp.circle(x, 306, 24, fill=(26, 18, 44), outline=(120, 92, 170), w=4)
            tp.circle(x, 306, 9, fill=(120, 92, 170))
    else:
        x, y = (240 if k == 1 else 142), 344
        z = 1.0
        for d in (-1, 1):
            tp.line([(x + d * 13, y - 74), (x + d * 17, y - 6)], 25, B)
            tp.line([(x + d * 13, y - 74), (x + d * 17, y - 8)], 17, (46, 50, 74))
        tp.poly(P.suave([(x - 32, y - 70), (x - 34, y - 130), (x - 14, y - 146), (x + 14, y - 146), (x + 34, y - 130), (x + 32, y - 70)]), fill=(80, 170, 190), outline=B, w=5)
        tp.circle(x + 2 * s, y - 172, 27, fill=(244, 204, 172), outline=B, w=4)
        tp.poly(P.suave([(x - 32 + 2 * s, y - 150), (x - 36 + 2 * s, y - 178), (x - 22 + 2 * s, y - 206), (x + 10 + 2 * s, y - 210), (x + 34 + 2 * s, y - 188), (x + 35 + 2 * s, y - 156), (x + 24 + 2 * s, y - 180), (x - 4 + 2 * s, y - 190), (x - 22 + 2 * s, y - 174)]), fill=(246, 214, 120), outline=B, w=3)
        for d in (-1, 1):
            tp.circle(x + d * 11 + 2 * s, y - 170, 9, outline=B, w=3)
            tp.circle(x + d * 11 + 2 * s, y - 170, 3, fill=B)
        tp.line([(x - 3 + 2 * s, y - 170), (x + 3 + 2 * s, y - 170)], 3, B)
        tp.arc(x + 2 * s, y - 160, 9, 25, 155, 3, (190, 60, 80))
        f = bajo(x - 4, y - 88, 0.72, -14)
        a = 6 * s
        tp.line([(x - 30, y - 124), (x - 56, y - 96), (f(-6, 0)[0], f(-6, 0)[1] + a)], 19, B)
        tp.line([(x - 30, y - 124), (x - 56, y - 96), (f(-6, 0)[0], f(-6, 0)[1] + a)], 12, (80, 170, 190))
        tp.circle(f(-6, 0)[0], f(-6, 0)[1] + a, 9, fill=(244, 204, 172), outline=B, w=3)
        h = f(118 + 14 * math.sin(t * 2), 0)
        tp.line([(x + 30, y - 124), (x + 50, y - 96), h], 19, B)
        tp.line([(x + 30, y - 124), (x + 50, y - 96), h], 12, (80, 170, 190))
        tp.circle(h[0], h[1], 9, fill=(244, 204, 172), outline=B, w=3)
        if k == 1:
            P.notas(tp, t, 60, 130, 280, 110, 3, COLOR, 1.0)
            P.notas(tp, t + 0.6, 370, 424, 280, 110, 3, COLOR, 1.0)
        else:
            u = min(1, (t - TT["mil"]) / 1.3) if TT else min(1, (t % 1.8) / 1.2)
            n = int(10000 * smooth(u))
            m_ = int(9 * u) + 1
            for i in range(m_):
                P.disco(tp, 306 + (i % 3) * 56, 158 + (i // 3) * 54, 25, ((240, 90, 110), (250, 200, 80), (110, 200, 190))[(i * 2) % 3], t + i, 0.5)
            tp.rect(276, 304, 444, 346, fill=COLOR, outline=B, w=4, r=10)
            tp.text(360, 325, ("%d.%03d" % (n // 1000, n % 1000)) if n > 999 else str(n), "arialblack", 28, B)


SPEC = P.spec(
    533, "violeta", "pop", ['FALTÓ EL BAJISTA', 'Y ELLA HIZO', 'HISTORIA'], 'Carol', 'falto', '¡FALTÓ!',
    fondos=[(None, 87), ('cubrir', 99), ('diez mil', 83)],
    poses=[(None, 'señala'), ('falto', 'susto'), ('Carol', 'explica'), ('cubrir', 'explica'), ('diez mil', 'festeja'), ('instrumento', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Carol', 'cubrir', 'CAROL KAYE,', 'LOS ÁNGELES, 1963'), ('cubrir', 'calcula', 'DE LA GUITARRA', 'AL BAJO'), ('calcula', 'instrumento', 'UNAS 10.000', 'SESIONES')],
    preg=('instrumento', '¿Qué instrumento', 'de casualidad?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'cub': 'cubrir', 'mil': 'diez mil'})
