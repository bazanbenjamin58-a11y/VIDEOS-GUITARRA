"""210 La llavecita que cambia todo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=210, nombre='La llavecita que cambia todo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 58),
           texto='¿Esa llavecita de la eléctrica? ¡Cambia toda la guitarra! Hacia el lado del mástil suena más redonda y oscura, ideal para solos suaves. Hacia el puente, más brillante y filosa, ideal para riffs. ¿Por qué? Porque la cuerda vibra distinto en cada lugar. ¿Vos dónde la dejás siempre?')


def dibujo(tp, w, h, t, ki):
    k = P.paso(t, TT, "x", dur=0.3)
    P.tit(tp, w, "MÁSTIL" if k < 0.5 else "PUENTE", AC)
    tp.rect(35, 95, 445, 235, fill=(214, 70, 60), outline=TINTA, w=5, r=14)
    for i, x in enumerate((120, 240, 360)):
        on = (i == 0 and k < 0.5) or (i == 2 and k >= 0.5)
        tp.rect(x - 24, 110, x + 24, 220, fill=(255, 225, 120) if on else (250, 246, 236), outline=TINTA, w=4, r=22)
        for j in range(6):
            tp.circle(x, 124 + j * 16.5, 5, fill=(110, 110, 120))
    for j in range(6):
        P.vibra(tp, 35, 445, 124 + j * 16.5, 4, t + j, 2, (235, 235, 240))
    tp.rect(60, 275, 180, 300, fill=(60, 40, 44), outline=TINTA, w=4, r=12)
    x = 78 + 84 * k
    tp.line([(120, 288), (x, 262)], 13, (225, 225, 232))
    tp.circle(x, 260, 14, fill=(250, 246, 236), outline=TINTA, w=4)
    if k < 0.5:
        P.onda(tp, 215, 445, 305, 26, t, (120, 60, 90), 8, 0.05)
    else:
        P.onda(tp, 215, 445, 305, 26, t, (255, 120, 40), 6, 0.17, 0.5)
    tp.text(120, 338, "LLAVE", "arialblack", 26, TINTA)


SPEC = P.spec(
    210, "rojo", "rock", ['LA LLAVECITA', 'QUE CAMBIA', 'TODO'], 'mastil', 'Cambia', '¡TODO!',
    fondos=[(None, 86), ('mastil', 87), ('puente', 126)],
    poses=[(None, 'señala'), ('Cambia', 'festeja'), ('mastil', 'explica'), ('puente', 'festeja'), ('vibra', 'explica'), ('dejas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('mastil', 'puente', 'LADO DEL MÁSTIL:', 'REDONDA Y OSCURA'), ('puente', 'vibra', 'LADO DEL PUENTE:', 'BRILLANTE Y FILOSA'), ('vibra', 'dejas', 'LA CUERDA VIBRA', 'DISTINTO')],
    preg=('dejas', '¿Dónde la dejás', 'siempre?'),
    lado='izq', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Hacia el puente'})
