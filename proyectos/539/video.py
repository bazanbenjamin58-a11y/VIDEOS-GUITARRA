"""539 El instrumento que es un dragón."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=539, nombre='El instrumento que es un dragón', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 70),
           texto='¡Este instrumento es un dragón! Al koto japonés le pusieron nombres de dragón por todas partes: cabeza, cola, ojos, cuernos y hasta lengua. Mide casi dos metros, y tiene trece cuerdas. ¿Y cómo se afina? Moviendo unos puentecitos, uno por cada cuerda. Si tu guitarra fuera un animal, ¿cuál sería?')


def dibujo(tp, w, h, t, ki):
    B = (50, 28, 34)
    k = 1 if TT and t >= TT["p"] or not TT and t % 6 > 3.4 else 0
    P.tit(tp, w, "¡Y SE AFINA ASÍ!" if k else "KOTO = DRAGÓN", AC, m=42)
    tp.rect(40, 84, 446, 352, fill=(252, 226, 214))
    tp.circle(330, 150, 48, fill=(240, 120, 100))
    for i in range(4):
        x = (t * 9 + i * 130) % 480 - 20
        if 84 < x < 402:
            tp.ellipse(x - 40, 106 + i * 15, x + 40, 118 + i * 15, fill=(255, 244, 236))
    # cuerpo: tabla larga en perspectiva
    y = lambda x: 252 - 10 * math.sin(math.pi * (x - 120) / 300) + 2.2 * math.sin(t * 2.2 + x * 0.012)
    xs = [132 + i * 12 for i in range(24)]
    tp.poly([(x, y(x) - 34) for x in xs] + [(x, y(x) + 34) for x in xs[::-1]], fill=(206, 134, 74), outline=B, w=5)
    tp.poly([(x, y(x) + 34) for x in xs] + [(x, y(x) + 58) for x in xs[::-1]], fill=(150, 88, 48), outline=B, w=5)
    for i in range(1, 7):
        a = 132 + i * 42
        tp.arc(a, y(a) + 46, 11, 180, 360, 3, (190, 120, 66))
    # cola
    s = math.sin(t * 3)
    tp.poly(P.suave([(402, y(402) - 30), (424, 226 + 6 * s), (430, 178 + 10 * s), (414, 150 + 10 * s), (440, 164 + 10 * s), (442, 222 + 6 * s), (426, 288), (402, y(402) + 54)]), fill=(90, 160, 110), outline=B, w=5)
    tp.poly([(414, 150 + 10 * s), (402, 126 + 12 * s), (424, 138 + 12 * s), (438, 122 + 12 * s), (440, 164 + 10 * s)], fill=(240, 190, 80), outline=B, w=4)
    # cuerdas y puentes
    for i in range(13):
        d = -29 + i * 4.85
        pu = 172 + i * 13 + (24 * math.sin(t * 2.6 + i * 0.7) * (1 if k else 0.0))
        toca = (int(t * 6) * 5) % 13 == i
        am = 2.4 * math.sin(t * 70) if toca else 0
        tp.line([(136, y(136) + d), (pu, y(pu) + d - 5), ((pu + 396) / 2, y(300) + d + am), (396, y(396) + d)], 2, (255, 246, 226) if not toca else (255, 220, 90))
        tp.poly([(pu - 6, y(pu) + d + 4), (pu, y(pu) + d - 7), (pu + 6, y(pu) + d + 4)], fill=(240, 80, 80) if k else WHITE, outline=B, w=2)
    # cabeza de dragón
    m = TT["l"] if TT else 0
    le = (1 if m <= t < m + 1.6 else 0.25) if TT else 0.5 + 0.5 * math.sin(t * 3)
    hx, hy = 98, 226 + 3 * s
    tp.poly([(64, hy + 22), (54 - 8 * le, hy + 30 + 4 * s), (42, hy + 24 + 8 * s), (52, hy + 38 + 4 * s), (42, hy + 48 + 6 * s), (60, hy + 42), (74, hy + 34)], fill=(230, 50, 70), outline=B, w=3)
    for a in (86, 116):
        tp.poly(P.suave([(a, hy - 40), (a + 2, hy - 74), (a + 22, hy - 92), (a + 16, hy - 70), (a + 18, hy - 40)]), fill=(240, 190, 80), outline=B, w=4)
    tp.poly(P.suave([(144, hy - 34), (120, hy - 50), (84, hy - 44), (66, hy - 18), (46, hy - 8), (46, hy + 14), (72, hy + 20), (72, hy + 34), (58, hy + 46), (92, hy + 58), (144, hy + 60)]), fill=(110, 180, 120), outline=B, w=5)
    tp.line([(50, hy + 15), (86, hy + 19), (100, hy + 10)], 4, B)
    for i in range(3):
        tp.poly([(54 + i * 11, hy + 15), (59 + i * 11, hy + 25), (64 + i * 11, hy + 16)], fill=WHITE, outline=B, w=2)
    tp.circle(54, hy + 1, 3.6, fill=B)
    oj = 0.15 if t % 3 > 2.85 else 1
    tp.ellipse(88, hy - 22 - 11 * oj, 112, hy - 22 + 11 * oj, fill=(255, 236, 130), outline=B, w=3)
    tp.ellipse(94, hy - 22 - 7 * oj, 102, hy - 22 + 7 * oj, fill=B)
    for i, (a, b) in enumerate(((118, 14), (132, 34), (112, 40), (134, -10))):
        tp.arc(a, hy + b, 8, 200, 340, 3, (60, 120, 80))
    # carteles de las partes
    if not k:
        partes = (("CABEZA", 92, 116, "c1"), ("COLA", 392, 108, "c2"), ("LENGUA", 96, 318, "l"))
        for s_, a, b, q in partes:
            on = t >= TT[q] if TT else True
            if on:
                w_ = 15 * len(s_) + 22
                tp.rect(a - w_ / 2, b - 15, a + w_ / 2, b + 15, fill=WHITE, outline=B, w=4, r=9)
                tp.text(a, b, s_, "arialblack", 20, AC)
    else:
        for i in range(3):
            q = 200 + i * 70 + 10 * math.sin(t * 2.6)
            P.nota(tp, q, 150 - 12 * math.sin(t * 3 + i * 2), 0.9, AC)


SPEC = P.spec(
    539, "rojo", "folk", ['ESTE', 'INSTRUMENTO ES', 'UN DRAGÓN'], 'koto', 'dragon', '¡UN DRAGÓN!',
    fondos=[(None, 126), ('Mide', 119), ('puentecitos', 126)],
    poses=[(None, 'señala'), ('dragon', 'susto'), ('koto', 'explica'), ('Mide', 'explica'), ('puentecitos', 'festeja'), ('animal', 'señala')],
    dibujo=dibujo,
    tarjetas=[('koto', 'Mide', 'EL KOTO,', 'DE JAPÓN'), ('Mide', 'como', 'CASI 2 METROS,', '13 CUERDAS'), ('como', 'animal', 'SE AFINA CON', 'PUENTECITOS')],
    preg=('animal', 'Si tu guitarra', 'fuera un animal…'),
    lado='der', transicion='fundido', ambiente='hojas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'c1': 'cabeza', 'c2': 'cola', 'l': 'lengua', 'p': 'como se afina'})
