"""371 Una guitarra que suena como dos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=371, nombre='Una guitarra que suena como dos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 74),
           texto='¡Una sola guitarra que suena como dos! El pulgar hace de bajista: va y viene entre dos cuerdas graves, parejo como un reloj. Y arriba, los otros dedos cantan la melodía. Se llama Travis picking, por Merle Travis. Empezá solo con el pulgar, bien lento. ¿Te sale que no se frene?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "TRAVIS PICKING", AC)
    v = t * 4
    n = int(v) % 8
    f = v % 1
    cuerdas = [104 + i * 32 for i in range(6)]
    tp.rect(40, 86, 440, 284, fill=(236, 204, 150), outline=TINTA, w=5, r=14)
    bajo = {0: 5, 2: 3, 4: 4, 6: 3}
    agudo = {0: 1, 3: 0, 5: 1, 7: 2}
    for i, y in enumerate(cuerdas):
        vib = 0
        if bajo.get(n) == i or agudo.get(n) == i:
            vib = 6 * (1 - f)
        tp.line([(46 + k * 19.4, y + vib * math.sin(math.pi * k / 20) * math.sin(t * 60 + k)) for k in range(21)], 2.4 + i * 0.9, (120, 84, 50) if i > 2 else (150, 150, 160))
    for k in range(8):
        x = 78 + k * 46
        if k in bajo:
            on = k == n
            tp.circle(x, cuerdas[bajo[k]], 19 if on else 14, fill=(30, 110, 190) if on else (120, 170, 214), outline=TINTA, w=3)
            tp.text(x, cuerdas[bajo[k]], "P", "arialblack", 19 if on else 15, WHITE)
        if k in agudo:
            on = k == n
            tp.circle(x, cuerdas[agudo[k]], 17 if on else 12, fill=(240, 110, 50) if on else (248, 184, 140), outline=TINTA, w=3)
    x = 78 + n * 46
    tp.poly([(x - 10, 290), (x + 10, 290), (x, 276)], fill=AC)
    b = 1 if n % 2 == 0 else -1
    for j, (cx, c, s) in enumerate(((132, (30, 110, 190), "BAJO"), (334, (240, 110, 50), "MELODÍA"))):
        tp.circle(cx - (44 if j == 0 else 76), 326 + (3 * b if j == 0 else 0), 14, fill=c, outline=TINTA, w=3)
        tp.text(cx + 14, 326, s, "arialblack", 26, c)


SPEC = P.spec(
    371, "verde", "folk", ['UNA GUITARRA', 'QUE SUENA', 'COMO DOS'], 'El pulgar', 'dos', '¿SON DOS?',
    fondos=[(None, 101), ('Y arriba', 85), ('Empeza', 114)],
    poses=[(None, 'señala'), ('dos', 'susto'), ('El pulgar', 'explica'), ('Y arriba', 'explica'), ('Empeza', 'festeja'), ('Te sale', 'señala')],
    dibujo=dibujo,
    tarjetas=[('El pulgar', 'Y arriba', 'EL PULGAR ES', 'EL BAJISTA'), ('Y arriba', 'Empeza', 'LOS DEDOS SON', 'EL CANTANTE'), ('Empeza', 'Te sale', 'PRIMERO, SOLO', 'EL PULGAR')],
    preg=('Te sale', '¿Te sale que', 'no se frene?'),
    lado='izq', transicion='persiana', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
