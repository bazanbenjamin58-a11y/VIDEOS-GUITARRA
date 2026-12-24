"""303 Abrió un libro y salió un clásico."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=303, nombre='Abrió un libro y salió un clásico', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 64),
           texto='¡Abrió un libro en cualquier página, y le salió un clásico! George Harrison se propuso escribir con lo primero que leyera. Le tocó: llora suavemente. Así nació While My Guitar Gently Weeps, ¡con un solo de su amigo Eric Clapton! Abrí un libro ahora: ¿qué te salió?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "LO PRIMERO QUE VIO", AC)
    P.libro(tp, 240, 218, 1.0, (["", "LLORA", ""], ["", "SUAVE", ""]), (150, 60, 40), size=34)
    u = (t % 4.0) / 1.1
    if u < 1:
        q = math.pi * u
        x = 240 + 160 * math.cos(q)
        y = 40 * math.sin(q)
        tp.poly([(240, 138), (x, 122 - y), (x, 300 - y), (240, 314)], fill=(255, 250, 236), outline=(190, 176, 146), w=3)
        for i in range(4):
            tp.line([(240 + (x - 240) * 0.2, 172 + i * 32 - y * 0.2), (240 + (x - 240) * 0.85, 166 + i * 32 - y * 0.85)], 4, (206, 194, 168))
    for j in range(4):
        v = (t * 0.55 + j / 4) % 1
        gx, gy = (134, 186, 292, 346)[j], 246 + 96 * v * v
        r = 9 * min(1, v * 5)
        tp.circle(gx, gy, r, fill=(110, 190, 250))
        tp.poly([(gx - r * 0.86, gy - r * 0.5), (gx, gy - r * 2.3), (gx + r * 0.86, gy - r * 0.5)], fill=(110, 190, 250))
    P.notas(tp, t, 60, 420, 120, 92, 3, AC, 0.5)


SPEC = P.spec(
    303, "oro", "folk", ['ABRIÓ UN LIBRO', 'AL AZAR Y SALIÓ', 'UN CLÁSICO'], 'George', 'clasico', '¡AL AZAR!',
    fondos=[(None, 107), ('Le toco', 120), ('con un', 102)],
    poses=[(None, 'señala'), ('clasico', 'susto'), ('George', 'explica'), ('Le toco', 'explica'), ('con un', 'festeja'), ('Abri un', 'señala')],
    dibujo=dibujo,
    tarjetas=[('George', 'Le toco', 'HARRISON ESCRIBIÓ', 'CON LO QUE LEYÓ'), ('Le toco', 'con un', 'DOS PALABRAS:', 'LLORA SUAVEMENTE'), ('con un', 'Abri un', 'EL SOLO LO HIZO', 'ERIC CLAPTON')],
    preg=('Abri un', 'Abrí un libro:', '¿qué te salió?'),
    lado='der', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
