"""143 La nota que suena sin apretar."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=143, nombre='La nota que suena sin apretar', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 64),
           texto='Esta nota suena… ¡sin apretar la cuerda! Apoyá el dedo suavecito, justo arriba del metal del traste doce, tocá y sacalo enseguida. Suena como una campanita: es un armónico. También sale en el siete y en el cinco. ¿Te salió a la primera?')


def dibujo(tp, w, h, t, ki):
    u = t % 2.0
    tp.text(w / 2, 46, "ARMÓNICO", "arialblack", 44, AC)
    x0, x1, y = 40, w - 40, 205
    xm = (x0 + x1) / 2
    tp.rect(x0, y - 70, x1, y + 70, fill=(105, 65, 40), r=8)
    for i in range(5):
        x = x0 + (i + 0.0) * (x1 - x0) / 4
        tp.line([(x, y - 70), (x, y + 70)], 10 if i == 2 else 5, (255, 225, 120) if i == 2 else (215, 215, 222))
    a = 26 * math.exp(-max(0, u - 0.5) / 0.8) if u > 0.5 else 0
    for sg in (-1, 1):
        tp.line([(x0 + i * (x1 - x0) / 60, y + sg * a * math.sin(2 * math.pi * i / 60) * math.cos(t * 40)) for i in range(61)], 5, (250, 244, 225))
    if u < 0.65:
        tp.circle(xm, y - 24, 22, fill=(236, 188, 150), outline=TINTA, w=4)
    else:
        r = 30 + 42 * (u - 0.65)
        for j in range(8):
            q = math.radians(j * 45 + 20)
            tp.line([(xm + r * math.cos(q), y + r * 0.8 * math.sin(q)), (xm + (r + 20) * math.cos(q), y + (r + 20) * 0.8 * math.sin(q))], 6, (255, 205, 60))
    tp.text(xm, 304, "TRASTE 12", "arialblack", 30, TINTA)
    tp.text(xm, 346, "APOYÁ" if u < 0.5 else "¡Y SOLTÁ!", "arialblack", 28, AC)


SPEC = P.spec(
    143, "azul", "lofi", ['ESTA NOTA SUENA', 'SIN APRETAR', 'LA CUERDA'], 'Apoya', 'apretar', '¡SIN APRETAR!',
    fondos=[(None, 135), ('Apoya', 111), ('Tambien', 113)],
    poses=[(None, 'señala'), ('apretar', 'susto'), ('Apoya', 'explica'), ('campanita', 'festeja'), ('Tambien', 'explica'), ('salio', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Apoya', 'campanita', 'APOYÁ SIN APRETAR', 'SOBRE EL METAL DEL 12'), ('campanita', 'Tambien', 'SUENA COMO UNA', 'CAMPANITA'), ('Tambien', 'salio', 'TAMBIÉN SALE', 'EN EL 7 Y EN EL 5')],
    preg=('salio', '¿Te salió a', 'la primera?'),
    lado='izq', transicion='circulo', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
