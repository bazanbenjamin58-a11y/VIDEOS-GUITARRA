"""474 La ciudad que se quedó sin música."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=474, nombre='La ciudad que se quedó sin música', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 66),
           texto='¡En la Biblia, una ciudad se queda sin ninguna música! En Apocalipsis dieciocho cae Babilonia, que se creía intocable. Un ángel anuncia: nunca más se va a oír arpa, flauta ni trompeta en vos. ¡Así suena el final! ¿Aguantarías un día entero sin música?')


def dibujo(tp, w, h, t, ki):
    B = (18, 12, 30)
    c = P.tramo(t, TT, "x", 1.08, 6) / 6
    ap = min(1, max(0, (c - 0.18) / 0.5))
    fin = ap >= 1
    P.tit(tp, w, "BABILONIA: ON" if ap < 0.05 else ("APAGÁNDOSE…" if not fin else "BABILONIA: OFF"), AC if not fin else (150, 140, 170), m=41)
    tp.rect(34, 82, 446, 360, fill=P.lerp3((92, 44, 120), (28, 24, 44), ap))
    tp.circle(384, 124, 23, fill=P.lerp3((255, 236, 190), (120, 116, 140), ap))
    ed = ((40, 96, 150), (102, 72, 206), (164, 110, 176), (270, 96, 188), (330, 66, 226), (384, 58, 160))
    n = 0
    for k, (x, a, h) in enumerate(ed):
        y = 330 - h
        col = P.lerp3(((196, 110, 70), (70, 100, 180), (180, 90, 110), (200, 130, 70), (80, 110, 190), (170, 90, 90))[k], (52, 48, 70), ap)
        tp.rect(x, y, x + a, 332, fill=col, outline=B, w=4)
        for i in range(int(a // 22) + 1):
            xx = x + 2 + i * (a - 14) / max(1, int(a // 22))
            tp.rect(xx, y - 11, xx + 11, y + 2, fill=col, outline=B, w=3)
        if k == 2:
            tp.poly([(x + 28, 332), (x + 28, 262)] + [(x + 52 - 24 * math.cos(math.pi * j / 8), 262 - 24 * math.sin(math.pi * j / 8)) for j in range(9)] + [(x + 78, 262), (x + 78, 332)], fill=P.lerp3((255, 206, 100), (30, 26, 46), ap), outline=B, w=4)
        for r in range(int(h // 42)):
            for i in range(int(a // 30)):
                if k == 2 and r < 2:
                    continue
                on = ((n * 37) % 23) / 23 > ap
                n += 1
                wx, wy = x + 14 + i * 28, 312 - r * 38
                if wy - 22 > y + 12:
                    tp.rect(wx, wy - 22, wx + 14, wy, fill=(255, 222, 120) if on else (30, 26, 46), outline=B, w=2, r=3)
    tp.rect(34, 330, 446, 360, fill=P.lerp3((110, 64, 90), (34, 30, 50), ap))
    for i in range(7):
        x = 62 + i * 58
        if ap < i / 8:
            u = (t * 0.4 + i * 0.31) % 1
            e = min(1, u * 5, (1 - u) * 5)
            if e > 0.2:
                P.nota(tp, x, 210 - 80 * u, 0.8 * e, ((255, 206, 90), (255, 140, 200), (140, 220, 255))[i % 3])
        else:
            z = P.giro(x, 352, 0.62, 78)
            tp.ellipse(z(0, 0)[0] - 7, z(0, 0)[1] - 5, z(0, 0)[0] + 7, z(0, 0)[1] + 5, fill=(110, 104, 130))
            tp.line([z(8, 0), z(8, -36)], 4, (110, 104, 130))
    sw = 238
    tp.rect(sw - 25, 92, sw + 25, 152, fill=(236, 232, 244), outline=B, w=4, r=8)
    d = -9 if ap < 0.02 else 9
    tp.rect(sw - 10, 104, sw + 10, 140, fill=(120, 116, 136), outline=B, w=3, r=5)
    tp.rect(sw - 8, 122 + d - 8, sw + 8, 122 + d + 8, fill=(120, 230, 140) if ap < 0.02 else (230, 90, 100), outline=B, w=3, r=4)
    if fin:
        k = int(t * 2) % 4
        for i in range(k):
            tp.circle(214 + i * 24, 190, 6, fill=(170, 160, 190))


SPEC = P.spec(
    474, "violeta", "lofi", ['LA CIUDAD QUE', 'SE QUEDÓ SIN', 'NADA DE MÚSICA'], 'Apocalipsis', 'ninguna', '¡APAGÓN!',
    fondos=[(None, 154), ('angel', 112), ('final', 149)],
    poses=[(None, 'señala'), ('ninguna', 'susto'), ('Apocalipsis', 'explica'), ('angel', 'explica'), ('final', 'susto'), ('Aguantarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Apocalipsis', 'angel', 'APOCALIPSIS 18:', 'CAE BABILONIA'), ('angel', 'Asi suena', 'NI ARPA, NI FLAUTA,', 'NI TROMPETA'), ('Asi suena', 'Aguantarias', 'EL FINAL SUENA', 'A SILENCIO')],
    preg=('Aguantarias', '¿Un día sin', 'música?'),
    lado='der', transicion='fundido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'nunca mas'})
