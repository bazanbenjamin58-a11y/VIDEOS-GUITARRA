"""247 Asturias se escribió para piano."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=247, nombre='Asturias se escribió para piano', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 60),
           texto='¡Este clásico de la guitarra se escribió para piano! Isaac Albéniz compuso Asturias pensando en el piano, pero imitando una guitarra. Después la pasaron a las seis cuerdas, y ahí se volvió famosa. ¡Y ni siquiera se llamaba así: el nombre se lo puso el editor! ¿La escuchaste en piano?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "DEL PIANO A LA GUITARRA", TINTA)
    seq = (2, 5, 2, 7, 2, 9, 2, 5)
    n_ = t * 3.2
    i = seq[int(n_) % 8]
    P.teclado(tp, 40, 84, 440, 166, 12, [i], (214, 96, 60))
    tp.rect(40, 236, 440, 350, fill=(96, 58, 34), outline=TINTA, w=5, r=6)
    for x in (120, 200, 280, 360):
        tp.line([(x, 239), (x, 347)], 5, (210, 200, 180))
    for s in range(6):
        y = 250 + s * 17
        tp.line([(43, y), (437, y)], 1.6 + s * 0.5, (240, 230, 200))
    for q in range(4):
        m = int(n_) - q
        u = (n_ - m) / 3.4
        if m < 0 or u > 1:
            continue
        i = seq[m % 8]
        x0 = 40 + (i + 0.5) * 400 / 12
        ys = 250 + (5 - i % 6) * 17
        y = 172 + (ys - 172) * min(1, u * 1.5)
        if u < 0.67:
            P.nota(tp, x0, y, 0.75, AC)
        else:
            tp.circle(x0, ys, 11, fill=(255, 190, 92), outline=TINTA, w=3)
            tp.circle(x0, ys, 11 + 30 * (u - 0.67) * 3, outline=(255, 190, 92), w=3)


SPEC = P.spec(
    247, "lacre", "vals", ['ESTE CLÁSICO DE', 'GUITARRA ERA', 'PARA PIANO'], 'Isaac', 'para piano', '¡PARA PIANO!',
    fondos=[(None, 90), ('pasaron', 80), ('nombre', 107)],
    poses=[(None, 'señala'), ('para piano', 'susto'), ('Isaac', 'explica'), ('pasaron', 'festeja'), ('nombre', 'explica'), ('escuchaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Isaac', 'pasaron', 'ALBÉNIZ, 1892:', 'PIANO QUE IMITA GUITARRA'), ('pasaron', 'siquiera', 'EN LAS SEIS CUERDAS', 'SE HIZO FAMOSA'), ('siquiera', 'escuchaste', 'EL NOMBRE LO', 'PUSO EL EDITOR')],
    preg=('escuchaste', '¿La escuchaste', 'en piano?'),
    lado='der', transicion='circulo', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
