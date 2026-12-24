"""370 Si decís chocolate tocás semicorcheas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=370, nombre='Si decís chocolate tocás semicorcheas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 66),
           texto='¡Si podés decir chocolate, podés tocar semicorcheas! Son cuatro sílabas parejas, en un solo golpe de pie. Ahora decí mamá: dos sonidos. Y pan: uno solo. Mezclalos: pan, mamá, chocolate, pan. ¡Eso ya es un ritmo de guitarra! ¿Qué otra palabra usarías vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "1 GOLPE, 4 SÍLABAS", AC)
    v = t * 1.5
    n = int(v * 4) % 4
    f = (v * 4) % 1
    for i, s in enumerate(("CHO", "CO", "LA", "TE")):
        x, y = 40 + i * 102, 96
        on = i == n
        e = 7 * (1 - f) if on else 0
        c = (120, 66, 36) if on else (150, 92, 56)
        tp.rect(x - e, y - e, x + 94 + e, y + 84 + e, fill=c, outline=(70, 36, 18), w=5, r=9)
        tp.rect(x + 12, y + 12, x + 82, y + 72, fill=P.lerp3(c, (255, 220, 180), 0.22 if on else 0.12), outline=(94, 50, 26), w=3, r=6)
        tp.text(x + 47, y + 42, s, "arialblack", 27 if on else 23, WHITE)
    for fila, (par, y) in enumerate(((("MA", "MÁ"), 200), (("PAN",), 262))):
        a = 402 / len(par)
        for i, s in enumerate(par):
            on = int((v % 1) * len(par)) == i
            tp.rect(40 + i * a, y, 40 + i * a + a - 8, y + 52, fill=((255, 170, 130), (250, 210, 120))[fila] if on else ((255, 222, 204), (252, 236, 196))[fila], outline=TINTA, w=4, r=9)
            tp.text(40 + i * a + a / 2 - 4, y + 26, s, "arialblack", 28, TINTA)
    k = v % 1
    al = 16 * max(0, math.sin(math.pi * k))
    P.zapatilla(tp, 212, 350, 0.56, -al, (60, 110, 200), TINTA)
    tp.line([(200, 354), (276, 354)], 5, TINTA)
    if k < 0.2:
        for d in (-1, 1):
            tp.line([(246 + d * 42, 344), (246 + d * 58, 334)], 5, AC)


SPEC = P.spec(
    370, "naranja", "pop", ['DECÍ CHOCOLATE', 'Y YA TENÉS', 'RITMO'], 'Son cuatro', 'chocolate', '¡CHOCOLATE!',
    fondos=[(None, 102), ('Ahora', 120), ('Mezclalos', 96)],
    poses=[(None, 'señala'), ('chocolate', 'susto'), ('Son cuatro', 'explica'), ('Ahora', 'explica'), ('Eso ya', 'festeja'), ('Que otra', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Son cuatro', 'Ahora', 'CHO-CO-LA-TE:', '4 POR GOLPE'), ('Ahora', 'Mezclalos', 'MA-MÁ: 2', 'PAN: 1'), ('Mezclalos', 'Que otra', 'PAN, MAMÁ,', 'CHOCOLATE, PAN')],
    preg=('Que otra', '¿Qué otra palabra', 'usarías?'),
    lado='der', transicion='circulo', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
