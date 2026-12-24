"""707 La nota que no se muere nunca."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=707, nombre='La nota que no se muere nunca', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 78),
           texto='¡Una guitarra puede sonar como un violín, sin púa y sin arco! El truco es una cajita que entra en la mano, el E-Bow. La inventó Greg Heet en mil novecientos sesenta y nueve. Adentro tiene un electroimán que empuja la cuerda sin tocarla, y la nota no se muere nunca. Eso sí: va de a una cuerda. ¿Qué tema tocarías así?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("a", "n"), 2.3)
    B = (16, 34, 50)
    P.tit(tp, w, ("SIN PÚA NI ARCO", "MIRÁ SIN TOCAR", "NO SE MUERE NUNCA")[k], AC, m=46)
    s = math.sin(t * 2.4)
    CI = (80, 220, 255)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(40, 40, 84))
        tp.rect(34, 176, 446, 330, fill=(150, 90, 60))
        tp.rect(34, 176, 446, 184, fill=(110, 60, 40))
        tp.rect(34, 322, 446, 330, fill=(110, 60, 40))
        for i in range(6):
            tp.rect(70 + i * 68, 184, 75 + i * 68, 322, fill=(220, 224, 232))
        for i in range(6):
            y = 198 + i * 22
            if i == 2:
                P.vibra(tp, 34, 446, y, 7, t, 6, (255, 220, 110))
            else:
                tp.line([(34, y), (446, y)], 3 + i * 0.6, (226, 230, 236))
        x = 236 + 40 * math.sin(t * 0.9)
        tp.poly(P.suave([(x - 66, 218), (x - 58, 192), (x + 10, 184), (x + 66, 196), (x + 70, 222), (x + 40, 236), (x - 50, 238)]), fill=(196, 204, 216), outline=B, w=6)
        tp.circle(x + 44, 212, 8, fill=CI if int(t * 4) % 2 else (40, 120, 150), outline=B, w=3)
        tp.text(x - 8, 212, "E-BOW", "arialblack", 18, B)
        for i in range(3):
            u = (t * 0.8 + i / 3) % 1
            tp.arc(x, 236, 26 + 44 * u, 30, 150, 4, CI)
        tp.text(118, 118, "PÚA", "arialblack", 26, (230, 236, 246))
        tp.text(240, 118, "DEDOS", "arialblack", 26, (230, 236, 246))
        tp.text(368, 118, "ARCO", "arialblack", 26, (230, 236, 246))
        for x0, x1 in ((86, 150), (188, 292), (322, 414)):
            tp.line([(x0, 126), (x1, 110)], 6, (255, 90, 90))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(24, 34, 60))
        tp.poly([(120, 92), (360, 92), (360, 186), (330, 206), (150, 206), (120, 186)], fill=(196, 204, 216), outline=B, w=6)
        for d, c, n in ((-1, (230, 70, 70), "N"), (1, (70, 130, 230), "S")):
            x = 240 + d * 54
            tp.rect(x - 26, 112, x + 26, 190, fill=c, outline=B, w=5)
            tp.text(x, 130, n, "arialblack", 26, WHITE)
            for j in range(4):
                tp.line([(x - 32, 150 + j * 10), (x + 32, 146 + j * 10)], 6, (240, 170, 80))
        a = 20 * math.sin(t * 13)
        pts = [(40 + i * 10, 278 + a * math.sin(math.pi * i / 40) ** 2) for i in range(41)]
        for g in (1, -1):
            tp.line([(u, 278 + g * 20 * math.sin(math.pi * (u - 40) / 400) ** 2) for u, v_ in pts], 2.4, (70, 90, 130))
        tp.line(pts, 9, (255, 220, 110))
        up = math.cos(t * 13) < 0
        for i in range(5):
            x = 190 + i * 25
            y0, y1 = (258, 220) if up else (220, 258)
            tp.line([(x, y0), (x, y1)], 5, CI)
            dy = -9 if y1 < y0 else 9
            tp.poly([(x - 8, y1 - dy), (x, y1 + dy * 0.4), (x + 8, y1 - dy)], fill=CI)
        tp.text(240, 336, "¡TE EMPUJO, TE EMPUJO!", "arialblack", 21, CI)
    else:
        tp.rect(34, 82, 446, 360, fill=(24, 34, 60))
        for f, (y, tx, c) in enumerate(((146, "CON PÚA", (255, 150, 120)), (268, "CON E-BOW", CI))):
            tp.text(48, y - 40, tx, "arialblack", 21, c, anchor="lm")
            u = (t * 0.42) % 1
            m = int(4 + 74 * u)
            pts = []
            for i in range(m):
                x = 48 + i * 5
                d = math.exp(-i * 0.075) if f == 0 else 1
                pts.append((x, y + 27 * d * math.sin(i * 1.15)))
            tp.line([(44, y), (440, y)], 2, (60, 76, 116))
            tp.line(pts, 6, c)
            q = pts[-1]
            tp.circle(q[0], q[1], 8, fill=WHITE)
        if (t * 0.42) % 1 > 0.45:
            tp.text(420, 106, "ZZZ…", "arialblack", 22, (150, 160, 190), anchor="rm")
        tp.text(240, 334, "LAAAAAAAAAAAAA…"[:4 + int((t * 0.42) % 1 * 12)], "arialblack", 26, CI)


SPEC = P.spec(
    707, "cian", "lofi", ['UNA GUITARRA', 'QUE SUENA COMO', 'UN VIOLÍN'], 'El truco', 'un violin', '¿¡SIN PÚA!?',
    fondos=[(None, 99), ('La invento', 111), ('Eso si', 105)],
    poses=[(None, 'señala'), ('un violin', 'susto'), ('El truco', 'explica'), ('La invento', 'explica'), ('sin tocarla', 'susto'), ('no se muere', 'festeja'), ('Eso si', 'explica'), ('Que tema', 'señala')],
    dibujo=dibujo,
    tarjetas=[('El truco', 'Adentro', 'EL E-BOW,', 'DE GREG HEET, 1969'), ('Adentro', 'Eso si', 'UN IMÁN MUEVE', 'LA CUERDA'), ('Eso si', 'Que tema', 'VA DE A UNA', 'CUERDA POR VEZ')],
    preg=('Que tema', '¿Qué tema', 'tocarías así?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'Adentro', 'n': 'no se muere'})
