"""284 Tu primer tapping."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=284, nombre='Tu primer tapping', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 58),
           texto='¡Con un dedo de la mano derecha en el mástil sonás a rockstar! Se llama tapping. Pisá el quinto traste con el índice, golpeá el doce con la derecha, soltá tirando un poquito, y martillá el ocho. Tres notas: doce, cinco, ocho. Lento primero, ¡y después volá! ¿Lo probaste?')


def dibujo(tp, w, h, t, ki):
    vel = 3.0
    n = int(t * vel)
    u = (t * vel) % 1
    i = n % 3
    P.tit(tp, w, "12 - 5 - 8", COLOR)
    x0, x1, y = 34, 450, 210
    tp.rect(x0, 128, x1, 292, fill=(96, 58, 40), outline=WHITE, w=4, r=6)
    dx = (x1 - x0) / 9
    for f in range(1, 9):
        tp.line([(x0 + f * dx, 131), (x0 + f * dx, 289)], 5, (206, 206, 214))
    for f in (7, 9):
        tp.circle(x0 + (f - 4.5) * dx + 0, 268, 6, fill=(226, 216, 196))
    for f in range(5, 14):
        tp.text(x0 + (f - 4.5) * dx, 314, str(f), "arialblack", 21, COLOR if f in (5, 8, 12) else (140, 120, 170))
    pos = {0: 12, 1: 5, 2: 8}[i]
    px = x0 + (pos - 4.5) * dx
    P.vibra(tp, x0 + 6, x1 - 6, y, 8 * math.exp(-u * 2.2), t, 6, (255, 236, 190))
    for f, c, l in ((5, (60, 150, 230), "1"), (8, (60, 150, 230), "3"), (12, (250, 90, 110), "T")):
        on = f == pos
        q = x0 + (f - 4.5) * dx
        alto = 0 if on or f == 5 else 34 * (1 if (f == 12) else 0.8)
        z = 1.25 if on else 1
        if on:
            tp.circle(q, y, 27 + 22 * u, outline=P.lerp3(c, (96, 58, 40), u), w=5)
        tp.circle(q, y - alto, 21 * z, fill=c if on or f == 5 else tuple(int(v * 0.7) for v in c), outline=WHITE, w=4)
        tp.text(q, y - alto, l, "arialblack", 24 * z, WHITE)
    tp.text(140, 346, "IZQUIERDA", "arialblack", 21, (110, 180, 250))
    tp.text(372, 346, "DERECHA", "arialblack", 21, (255, 130, 145))


SPEC = P.spec(
    284, "violeta", "rock", ['UN DEDO EN EL', 'MÁSTIL Y SONÁS', 'A ROCKSTAR'], 'llama', 'rockstar', '¡TAPPING!',
    fondos=[(None, 103), ('Pisa', 96), ('Lento', 132)],
    poses=[(None, 'señala'), ('rockstar', 'festeja'), ('llama', 'explica'), ('Pisa', 'explica'), ('Tres notas', 'festeja'), ('Lento', 'explica'), ('probaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('llama', 'Tres notas', '5 CON EL ÍNDICE,', '12 CON LA DERECHA'), ('Tres notas', 'Lento', '12 - 5 - 8', 'Y A REPETIR'), ('Lento', 'probaste', 'PRIMERO LENTO,', 'DESPUÉS VOLÁ')],
    preg=('probaste', '¿Lo', 'probaste?'),
    lado='der', transicion='persiana', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
