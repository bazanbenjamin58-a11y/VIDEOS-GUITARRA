"""142 Un minuto de araña."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=142, nombre='Un minuto de araña', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 64),
           texto='Un minuto de araña… ¡y tus dedos se despiertan! Un dedo por traste: uno, dos, tres, cuatro, en cada cuerda, de la gruesa a la finita. Lento, y sin levantar los dedos de más. La velocidad viene sola. ¿Vos calentás antes de tocar?')


def dibujo(tp, w, h, t, ki):
    paso = int(t * 5) % 24
    s, d = 6 - paso // 4, paso % 4 + 1
    tp.text(w / 2, 46, "LA ARAÑA", "arialblack", 44, AC)
    cols = ((225, 45, 55), (240, 140, 30), (45, 175, 85), (30, 110, 220))
    P.mastil(tp, w, [(s, f, str(f), cols[f - 1]) for f in range(1, d + 1)], TINTA, primero=1, trastes=4, y0=98, dy=34)
    tp.text(w / 2, 354, f"CUERDA {s}", "arialblack", 28, TINTA)


SPEC = P.spec(
    142, "verde", "pop", ['HACÉ LA ARAÑA', '1 MINUTO', 'ANTES DE TOCAR'], 'traste', 'despiertan', '¡DESPIERTAN!',
    fondos=[(None, 85), ('traste', 96), ('Lento', 126)],
    poses=[(None, 'señala'), ('despiertan', 'festeja'), ('traste', 'explica'), ('Lento', 'explica'), ('velocidad', 'festeja'), ('calentas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('traste', 'Lento', 'UN DEDO POR TRASTE', '1, 2, 3 Y 4'), ('Lento', 'velocidad', 'LENTO Y SIN', 'LEVANTAR DE MÁS'), ('velocidad', 'calentas', 'LA VELOCIDAD', 'VIENE SOLA')],
    preg=('calentas', '¿Vos calentás', 'antes de tocar?'),
    lado='der', transicion='barrido', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
