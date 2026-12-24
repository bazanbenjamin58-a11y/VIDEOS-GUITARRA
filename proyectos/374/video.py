"""374 Dos notas que dan miedo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=374, nombre='Dos notas que dan miedo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 74),
           texto='¡Dos notas que suenan a película de terror! Tocá juntas la quinta cuerda al aire, y la cuarta en el primer traste. ¿Escuchás la tensión? Se llama tritono. Ahora corré ese dedo un solo traste: ¡se va el monstruo, y vuelve la calma! ¿Con qué película lo asociás vos?')


def dibujo(tp, w, h, t, ki):
    calma = int(P.paso(t, TT, "x") > 0.5)
    P.tit(tp, w, "TRASTE 2: PAZ" if calma else "TRASTE 1: MIEDO", (120, 236, 160) if calma else (255, 110, 110), m=42)
    c = (90, 210, 130) if calma else (236, 70, 80)
    P.diagrama(tp, [(4, 2 if calma else 1, "", c)], (226, 236, 246), x0=62, y0=140, dx=35, dy=52, trastes=4, arriba=[(6, "X", (120, 130, 150)), (5, "O", c), (3, "X", (120, 130, 150)), (2, "X", (120, 130, 150)), (1, "X", (120, 130, 150))])
    for s, amp in ((5, 1), (4, 1)):
        x = 62 + (6 - s) * 35
        y0 = 140 if s == 5 else 140 + (2 if calma else 1) * 52 - 20
        a = 4 if calma else 6
        tp.line([(x + a * math.sin(math.pi * k / 12) * math.sin(t * (40 if calma else 53) + k), y0 + (348 - y0) * k / 12) for k in range(13)], 4, c)
    tp.circle(62 + 2 * 35, 140 + ((2 if calma else 1) - 0.5) * 52, 21, fill=c, outline=WHITE, w=3)
    tp.text(62 + 2 * 35, 140 + ((2 if calma else 1) - 0.5) * 52, "1" if not calma else "2", "arialblack", 24, WHITE)
    cx, cy = 356, 226
    if calma:
        cy += 4 * math.sin(t * 2)
        tp.circle(cx, cy, 72, fill=(255, 214, 90), outline=(20, 24, 34), w=5)
        for s in (-1, 1):
            tp.line([(cx + s * 26 - 12, cy - 12), (cx + s * 26, cy - 20), (cx + s * 26 + 12, cy - 12)], 6, (20, 24, 34))
        tp.line([(cx + 34 * math.cos(q), cy + 14 + 22 * math.sin(q)) for q in [i * math.pi / 10 for i in range(11)]], 7, (20, 24, 34))
    else:
        j = 3 * math.sin(t * 38)
        fan = [(cx + j + 70 * math.cos(q), cy - 20 + 74 * math.sin(q)) for q in [math.pi + i * math.pi / 14 for i in range(15)]]
        fan += [(cx + j + 70 - i * 17.5, cy + 78 + 12 * math.sin(i * 1.57 + t * 8)) for i in range(9)]
        tp.poly(fan, fill=(236, 240, 252), outline=(150, 160, 190), w=5)
        for s in (-1, 1):
            tp.ellipse(cx + j + s * 26 - 13, cy - 40, cx + j + s * 26 + 13, cy - 6, fill=(20, 24, 34))
            tp.circle(cx + j + s * 26 + 3, cy - 28, 4, fill=WHITE)
        tp.ellipse(cx + j - 18, cy + 8, cx + j + 18, cy + 50, fill=(20, 24, 34))


SPEC = P.spec(
    374, "cian", "lofi", ['DOS NOTAS QUE', 'SUENAN A', 'TERROR'], 'Toca', 'terror', '¡AAAH!',
    fondos=[(None, 132), ('Se llama', 104), ('Ahora', 157)],
    poses=[(None, 'señala'), ('terror', 'susto'), ('Toca', 'explica'), ('Se llama', 'explica'), ('se va', 'festeja'), ('Con que', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Toca', 'Se llama', '5ª AL AIRE +', '4ª EN EL TRASTE 1'), ('Se llama', 'Ahora', 'EL TRITONO:', 'PURA TENSIÓN'), ('Ahora', 'Con que', 'TRASTE 2:', 'VUELVE LA CALMA')],
    preg=('Con que', '¿Con qué película', 'lo asociás?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Ahora'})
