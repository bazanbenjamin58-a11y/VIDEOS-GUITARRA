"""276 El primer coro no fue de personas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=276, nombre='El primer coro no fue de personas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 60),
           texto='¡El primer coro de la Biblia no fue de personas! En el libro de Job, Dios cuenta que, cuando puso los cimientos de la tierra, cantaban juntas las estrellas del alba. Antes del primer instrumento, y antes del primer cantante, ¡ya había música! ¿Vos mirás las estrellas cuando tocás?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "JOB 38:7", COLOR)
    rnd = random.Random(3)
    for i in range(40):
        a, b = rnd.uniform(26, 454), rnd.uniform(80, 350)
        tp.circle(a, b, 1.4 + 1.2 * abs(math.sin(t * 2 + i)), fill=(226, 216, 255))
    for i, (x, y, r, c) in enumerate(((92, 150, 40, (255, 222, 110)), (212, 122, 32, (255, 190, 220)), (330, 138, 38, (160, 226, 255)), (418, 214, 28, (255, 222, 110)), (62, 258, 28, (190, 240, 170)))):
        y += 5 * math.sin(t * 2.4 + i)
        g = 0.1 * math.sin(t * 1.7 + i)
        pts = [(x + (r if q % 2 == 0 else r * 0.56) * math.sin(q * math.pi / 5 + g), y - (r if q % 2 == 0 else r * 0.56) * math.cos(q * math.pi / 5 + g)) for q in range(10)]
        tp.poly(pts, fill=c, outline=WHITE, w=4)
        m = 2 + 6 * abs(math.sin(t * 5 + i * 0.5)) * r / 36
        for d in (-1, 1):
            tp.arc(x + d * r * 0.22, y - r * 0.08, r * 0.1, 180, 360, 3, (50, 34, 80))
        tp.ellipse(x - 5, y + r * 0.24 - m, x + 5, y + r * 0.24 + m, fill=(130, 40, 80))
    k = smooth(min(1, (t * 0.36) % 1.6))
    x, y, r = 240, 300, 26 + 34 * k
    tp.circle(x, y, r, fill=(60, 140, 220), outline=WHITE, w=4)
    for a, b, p, q in ((-0.4, -0.3, 0.34, 0.26), (0.36, 0.1, 0.3, 0.36), (-0.16, 0.5, 0.26, 0.16)):
        tp.ellipse(x + r * (a - p), y + r * (b - q), x + r * (a + p), y + r * (b + q), fill=(110, 200, 110))
    P.notas(tp, t, 120, 370, 236, 180, 3, COLOR, 0.7)


SPEC = P.spec(
    276, "violeta", "epica", ['EL PRIMER CORO', 'NO FUE DE', 'PERSONAS'], 'libro', 'personas', '¡LAS ESTRELLAS!',
    fondos=[(None, 113), ('cimientos', 78), ('primer cantante', 125)],
    poses=[(None, 'señala'), ('personas', 'susto'), ('libro', 'explica'), ('cimientos', 'explica'), ('estrellas', 'festeja'), ('Antes', 'explica'), ('Vos miras', 'señala')],
    dibujo=dibujo,
    tarjetas=[('libro', 'estrellas', 'JOB 38: ANTES', 'DE TODO'), ('estrellas', 'Antes', 'CANTABAN LAS', 'ESTRELLAS DEL ALBA'), ('Antes', 'Vos miras', 'YA HABÍA', 'MÚSICA')],
    preg=('Vos miras', '¿Mirás las estrellas', 'cuando tocás?'),
    lado='izq', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
