"""308 Misión Imposible es argentina."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=308, nombre='Misión Imposible es argentina', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 60),
           texto='¡El tema de Misión Imposible lo escribió un argentino! Lalo Schifrin, de Buenos Aires. Va en cinco tiempos, y por eso te empuja para adelante. Además, el ritmo dice M, I, en código morse: dos rayas, dos puntos. ¡Largo, largo, corto, corto! ¿Te animás a marcarlo con la púa?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "M · I EN MORSE", AC)
    c = (t * 4.6) % 10
    act = 0 if c < 3 else 1 if c < 6 else 2 if c < 8 else 3
    for j, (x, a) in enumerate(((84, 52), (212, 52), (314, 17), (388, 17))):
        on = j == act
        col = AC if on else (62, 84, 66)
        e = 6 if on else 0
        tp.rect(x - a - e, 172 - 17 - e, x + a + e, 172 + 17 + e, fill=col, r=17 + e)
    tp.text(148, 112, "M", "arialblack", 40, WHITE if act < 2 else (120, 146, 122))
    tp.text(351, 112, "I", "arialblack", 40, WHITE if act > 1 else (120, 146, 122))
    for i in range(10):
        x = 66 + i * 39
        g = i in (0, 3, 6, 8)
        tp.circle(x, 232, 11 if g else 6, fill=AC if i == int(c) else ((150, 190, 130) if g else (62, 84, 66)))
    u = (t * 0.22) % 1
    pts = [(40 + i * 5, 312 + 17 * math.sin(i * 0.16)) for i in range(81)]
    k = int(80 * u)
    if k < 79:
        tp.line(pts[k:], 11, (206, 178, 130))
        tp.line(pts[k:], 4, (150, 120, 80))
    x, y = pts[k]
    for j in range(9):
        q = j * 2 * math.pi / 9 + t * 9
        r = 17 + 11 * math.sin(t * 31 + j * 2.1)
        tp.line([(x, y), (x + r * math.cos(q), y + r * math.sin(q))], 5, (255, 200, 70) if j % 2 else (255, 120, 40))
    tp.circle(x, y, 9, fill=(255, 250, 210))


SPEC = P.spec(
    308, "lima", "epica", ['MISIÓN IMPOSIBLE', 'LA ESCRIBIÓ UN', 'ARGENTINO'], 'Lalo', 'argentino', '¡ARGENTINO!',
    fondos=[(None, 111), ('Ademas', 117), ('Largo', 104)],
    poses=[(None, 'señala'), ('argentino', 'susto'), ('Lalo', 'explica'), ('Ademas', 'explica'), ('Largo', 'festeja'), ('Te animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Lalo', 'Ademas', 'LALO SCHIFRIN:', 'CINCO TIEMPOS'), ('Ademas', 'Largo', 'M: DOS RAYAS', 'I: DOS PUNTOS'), ('Largo', 'Te animas', 'LARGO, LARGO,', 'CORTO, CORTO')],
    preg=('Te animas', '¿Te animás', 'a marcarlo?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
