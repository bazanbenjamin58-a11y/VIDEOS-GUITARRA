"""433 El profesor que escribió el himno del Mundial."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=433, nombre='El profesor que escribió el himno del Mundial', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 66),
           texto='¡El himno del Mundial lo escribió un profesor de catequesis! En dos mil veintiuno, Fernando Romero le cambió la letra a un tema de La Mosca. Lo cantó con amigos, se hizo viral, y la banda lo grabó. ¡Hasta Messi lo eligió! ¿Te lo sabés entero?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "MUCHACHOS…", AC)
    B = (12, 14, 22)
    tp.rect(32, 82, 448, 362, fill=(36, 60, 104))
    for i in range(4):
        x = 86 + i * 103
        tp.poly([(x - 12, 82), (x + 12, 82), (x + 44, 210), (x - 44, 210)], fill=P.lerp3((36, 60, 104), (90, 130, 190), 0.4 + 0.3 * math.sin(t * 3 + i)))
        tp.rect(x - 22, 82, x + 22, 96, fill=(230, 240, 255), outline=B, w=3, r=4)
    ce, bl = (116, 190, 240), (250, 250, 252)
    pts = lambda dy: [(120 + i * 12, 118 + dy + 9 * math.sin(i * 0.5 - t * 6)) for i in range(21)]
    for k in range(3):
        tp.poly(pts(k * 30) + pts(k * 30 + 30)[::-1], fill=(ce, bl, ce)[k])
    x, y = 240, 163 + 9 * math.sin(10 * 0.5 - t * 6)
    P.rayos(tp, x, y, 9, 15, 12, (240, 180, 50), 0, 3)
    tp.circle(x, y, 9, fill=(255, 206, 70), outline=(200, 140, 30), w=2)
    tp.line([(118, 112), (118, 262)], 7, (190, 200, 214))
    for r, (yb, s, n) in enumerate(((286, 0.62, 9), (330, 0.8, 7), (384, 1.0, 6))):
        for i in range(n):
            x = 240 + (i - (n - 1) / 2) * 62 * s * 1.1
            if not 32 + 24 * s < x < 448 - 24 * s:
                continue
            k = r * 4 + i
            h = 10 * s * abs(math.sin(t * 6 + k * 0.9))
            y = yb - 74 * s - h
            if yb - 52 * s < 360:
                tp.poly([(x - 21 * s, min(360, yb - h)), (x - 19 * s, y + 22 * s), (x + 19 * s, y + 22 * s), (x + 21 * s, min(360, yb - h))], fill=bl, outline=B, w=3)
                for d in (-11, 5):
                    tp.poly([(x + d * s, min(359, yb - h - 2)), (x + d * s, y + 24 * s), (x + (d + 8) * s, y + 24 * s), (x + (d + 8) * s, min(359, yb - h - 2))], fill=ce)
            for d in (-1, 1):
                q = 0.3 * math.sin(t * 6 + k)
                tp.line([(x + d * 17 * s, y + 28 * s), (x + d * (30 + 6 * q) * s, y - 14 * s)], 9 * s, B)
                tp.line([(x + d * 17 * s, y + 28 * s), (x + d * (30 + 6 * q) * s, y - 14 * s)], 5.5 * s, (240, 194, 156))
            tp.circle(x, y, 19 * s, fill=(240, 194, 156), outline=B, w=3)
            tp.poly([(x - 19 * s, y - 4 * s), (x - 12 * s, y - 18 * s), (x + 8 * s, y - 20 * s), (x + 19 * s, y - 5 * s), (x, y - 9 * s)], fill=((60, 40, 32), (110, 70, 40), (30, 26, 30))[k % 3])
            tp.ellipse(x - 6 * s, y + 3 * s, x + 6 * s, y + (8 + 6 * abs(math.sin(t * 9 + k))) * s, fill=(150, 40, 50))
            for d in (-7, 7):
                tp.circle(x + d * s, y - 2 * s, 2.2 * s, fill=B)
    for i in range(16):
        u = (t * 0.35 + i * 0.137) % 1
        x = 44 + (i * 67) % 392 + 8 * math.sin(u * 9 + i)
        tp.rect(x, 100 + 236 * u, x + 7, 106 + 236 * u, fill=(ce, bl, (255, 206, 70))[i % 3])


SPEC = P.spec(
    433, "cian", "reggae", ['ESTE HIMNO LO', 'ESCRIBIÓ UN', 'PROFESOR'], 'En dos mil', 'profesor', '¡UN PROFE!',
    fondos=[(None, 103), ('amigos', 115), ('Messi', 147)],
    poses=[(None, 'señala'), ('profesor', 'susto'), ('En dos mil', 'explica'), ('amigos', 'explica'), ('Messi', 'festeja'), ('Te lo', 'señala')],
    dibujo=dibujo,
    tarjetas=[('En dos mil', 'amigos', 'FERNANDO ROMERO,', 'AÑO 2021'), ('amigos', 'Messi', 'SE HIZO VIRAL Y', 'LA MOSCA LA GRABÓ'), ('Messi', 'Te lo', 'LA FAVORITA', 'DE MESSI')],
    preg=('Te lo', '¿Te lo sabés', 'entero?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
