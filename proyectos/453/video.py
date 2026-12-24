"""453 El zumbido que quedó en el disco."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=453, nombre='El zumbido que quedó en el disco', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 66),
           texto='¡Este ruido fue un accidente, y quedó en el disco! En octubre de mil novecientos sesenta y cuatro, John Lennon apoyó la guitarra contra el amplificador… ¡y empezó a zumbar! Les encantó, lo repitieron a propósito, y así arranca I Feel Fine, de los Beatles. ¿La tuya se acopla?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡UUUOOONNNG!", AC, m=41)
    B = (22, 40, 48)
    tp.rect(44, 82, 450, 362, fill=(236, 222, 200))
    for i in range(7):
        tp.line([(44 + i * 58, 82), (44 + i * 58, 316)], 2, (220, 202, 176))
    tp.rect(44, 314, 450, 362, fill=(176, 120, 76))
    tp.line([(44, 314), (450, 314)], 4, B)
    c = t % 4.2
    k = min(1, c / 2.6)
    v_ = 1.6 * k * math.sin(t * 70)
    tp.rect(232, 158, 420, 336, fill=(60, 54, 62), outline=B, w=6, r=10)
    tp.rect(232, 158, 420, 190, fill=(222, 190, 130), outline=B, w=5, r=8)
    for i in range(5):
        tp.circle(258 + i * 26, 174, 8, fill=(40, 40, 50), outline=B, w=2)
        tp.line([(258 + i * 26, 174), (258 + i * 26 + 5, 168)], 2.4, WHITE)
    tp.circle(400, 174, 6, fill=P.lerp3((120, 30, 30), (255, 70, 60), 0.5 + 0.5 * k))
    tp.rect(246, 200, 406, 326, fill=(150, 110, 76), outline=B, w=4, r=6)
    for i in range(12):
        tp.line([(250 + i * 13.4, 204), (250 + i * 13.4, 322)], 2, (126, 88, 58))
    for cx in (288, 364):
        r = 32 + 4 * k * math.sin(t * 40)
        tp.circle(cx, 262, r, outline=(110, 76, 50), w=5)
        tp.circle(cx, 262, 11, fill=(110, 76, 50))
    guitar(tp, 150 + v_, 288, 0.46, 24, "acustica")
    for j in range(6):
        u = (t * 1.2 + j / 6) % 1
        if u > k * 1.05:
            continue
        a = P.lerp3((222, 60, 60), (236, 222, 200), 1 - k * (1 - u))
        tp.arc(232, 262, 10 + 34 * u, 150, 210, 5 * k + 1, a)
    m = 14 * k
    pts = [(56 + i * 9.6, 122 + (4 + m) * math.sin(i * 0.9 - t * 16) * (0.25 + 0.75 * i / 40)) for i in range(41)]
    tp.line(pts, 6, AC)
    tp.circle(196, 212, 4, fill=B) if False else None
    for j in range(3):
        q = t * 2.4 + j * 2.094
        x, y = 226 + 34 * math.cos(q), 228 + 18 * math.sin(q)
    P.rayos(tp, 146 + v_, 292, 66, 66 + 20 * k, 12, (222, 60, 60), t * 0.5, 5) if k > 0.35 else None


SPEC = P.spec(
    453, "turquesa", "rock", ['EL ACCIDENTE', 'QUE QUEDÓ EN', 'UN NÚMERO UNO'], 'octubre', 'accidente', '¡ZUUUMB!',
    fondos=[(None, 87), ('encanto', 117), ('arranca', 83)],
    poses=[(None, 'señala'), ('accidente', 'susto'), ('octubre', 'explica'), ('encanto', 'festeja'), ('arranca', 'explica'), ('La tuya', 'señala')],
    dibujo=dibujo,
    tarjetas=[('octubre', 'encanto', 'LENNON APOYÓ', 'LA GUITARRA'), ('encanto', 'arranca', 'LO REPITIERON', 'A PROPÓSITO'), ('arranca', 'La tuya', 'I FEEL FINE,', 'AÑO 1964')],
    preg=('La tuya', '¿La tuya', 'se acopla?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
