"""401 Un scratch de DJ sin DJ."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=401, nombre='Un scratch de DJ sin DJ', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 66),
           texto='¡Esta guitarra suena como un DJ haciendo scratch, y no hay ningún DJ! Tom Morello, de Rage Against the Machine, apaga un micrófono y deja el otro a pleno. Después mueve la llave, rápido, mientras frota las cuerdas. ¡Una perilla y una llave, nada más! ¿Lo probaste alguna vez?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "SCRATCH SIN DJ", AC)
    B = (16, 20, 20)
    on = (t * 6.4) % 2 < 1
    x, y = 132, 188
    tp.circle(x, y, 96, fill=(242, 234, 206), outline=(150, 142, 112), w=6)
    tp.text(x, y - 68, "0", "arialblack", 34, (190, 60, 50) if not on else (170, 160, 130))
    tp.text(x, y + 70, "10", "arialblack", 34, (40, 150, 60) if on else (170, 160, 130))
    for d in (-70, 70):
        tp.circle(x + d, y, 7, fill=(150, 142, 112))
        tp.line([(x + d - 4, y - 3), (x + d + 4, y + 3)], 2, B)
    tp.circle(x, y, 27, fill=(196, 202, 212), outline=B, w=4)
    tp.circle(x, y, 17, fill=(120, 126, 140))
    yy = y + (40 if on else -40)
    tp.line([(x, y), (x, yy)], 18, B)
    tp.line([(x, y), (x, yy)], 11, (214, 220, 230))
    tp.circle(x, yy, 17, fill=(255, 176, 60), outline=B, w=4)
    P.disco(tp, 344, 190, 96, (255, 96, 70), 0.10 * math.sin(t * 20), 1)
    m = 9 * math.sin(t * 20)
    tp.poly(P.suave([(338 + m, 118), (352 + m, 112), (368 + m, 122), (384 + m, 128), (404 + m, 96), (418 + m, 104), (400 + m, 150), (374 + m, 172), (356 + m, 168), (350 + m, 186), (338 + m, 184)]), fill=(240, 194, 156), outline=B, w=4)
    for i in range(35):
        q = (i - t * 16) % 6
        a = 34 * abs(math.sin(i * 1.7)) + 8 if q < 3 else 3
        xx = 36 + i * 12
        tp.line([(xx, 326 - a), (xx, 326 + a)], 6, AC if q < 3 else (70, 92, 70))


SPEC = P.spec(
    401, "lima", "rock", ['TU GUITARRA', 'PUEDE SONAR', 'COMO UN DJ'], 'Tom', 'ningun', '¡SIN DJ!',
    fondos=[(None, 86), ('Despues', 96), ('perilla', 103)],
    poses=[(None, 'señala'), ('ningun', 'susto'), ('Tom', 'explica'), ('Despues', 'explica'), ('perilla', 'festeja'), ('probaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Tom', 'Despues', 'UN MICRÓFONO EN CERO,', 'EL OTRO A PLENO'), ('Despues', 'perilla', 'MOVÉ LA LLAVE', 'RAPIDÍSIMO'), ('perilla', 'probaste', 'ALCANZA CON UNA', 'PERILLA Y UNA LLAVE')],
    preg=('probaste', '¿Lo probaste', 'alguna vez?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
