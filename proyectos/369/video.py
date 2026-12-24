"""369 Cuatro acordes y ya sonás flamenco."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=369, nombre='Cuatro acordes y ya sonás flamenco', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 68),
           texto='¡Con cuatro acordes ya sonás flamenco! La menor, Sol, Fa y Mi. Siempre para abajo, como bajando una escalera. Se llama cadencia andaluza, y está en miles de canciones. El secreto es quedarse en el Mi, como si faltara algo. ¡Esa tensión es puro flamenco! ¿La probás ahora?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "LA ESCALERA", AC, m=40)
    v = (t * 0.95) % 5
    n = min(3, int(v))
    f = v - int(v)
    for i, a in enumerate(("LAm", "SOL", "FA", "MI")):
        x, y = 48 + i * 101, 156 + i * 48
        on = i == n
        tp.rect(x, y, x + 101, 352, fill=((206, 60, 50), (226, 110, 50), (240, 160, 50), (110, 30, 50))[i] if on else ((236, 170, 160), (244, 196, 164), (250, 220, 170), (196, 150, 160))[i], outline=TINTA, w=5 if on else 3)
        tp.text(x + 50, y + 30, a, "arialblack", 32 if on else 27, WHITE if on else TINTA)
    xa, ya = 98 + n * 101, 156 + n * 48
    if n < 3 and v < 4:
        x = xa + 101 * smooth(f)
        y = ya + 48 * smooth(f) - 58 * math.sin(math.pi * f) - 20
    else:
        x, y = xa, ya - 20 - 22 * abs(math.sin(t * 7))
    f2 = P.giro(x, y, 1, 200 * (n + f) if v < 3 else 12 * math.sin(t * 7))
    tp.circle(x, y, 19, fill=(255, 214, 90), outline=TINTA, w=4)
    for q in range(5):
        a = q * 2 * math.pi / 5
        tp.circle(*f2(9 * math.cos(a), 9 * math.sin(a)), 3, fill=(206, 60, 50))
    g = 0.72 + 0.16 * math.sin(t * 3)
    cx, cy = 372, 172
    for i in range(9):
        a0, a1 = math.pi + g * (i - 4.5) * 0.36 + math.pi / 2, math.pi + g * (i - 3.5) * 0.36 + math.pi / 2
        tp.poly([(cx, cy), (cx + 78 * math.cos(a0), cy + 78 * math.sin(a0)), (cx + 82 * math.cos((a0 + a1) / 2), cy + 82 * math.sin((a0 + a1) / 2)), (cx + 78 * math.cos(a1), cy + 78 * math.sin(a1))], fill=(206, 40, 50) if i % 2 else (250, 230, 210), outline=TINTA, w=2)
    tp.circle(cx, cy, 6, fill=TINTA)


SPEC = P.spec(
    369, "rojo", "folk", ['CUATRO ACORDES', 'Y YA SONÁS', 'FLAMENCO'], 'La menor', 'flamenco', '¡OLÉ!',
    fondos=[(None, 156), ('Se llama', 93), ('El secreto', 88)],
    poses=[(None, 'señala'), ('flamenco', 'susto'), ('La menor', 'explica'), ('Se llama', 'explica'), ('Esa tension', 'festeja'), ('La probas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('La menor', 'Se llama', 'LAm · SOL', 'FA · MI'), ('Se llama', 'El secreto', 'CADENCIA', 'ANDALUZA'), ('El secreto', 'La probas', 'QUEDATE EN EL MI,', 'CON TENSIÓN')],
    preg=('La probas', '¿La probás', 'ahora?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
