"""244 La orquesta hecha de basura."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=244, nombre='La orquesta hecha de basura', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 62),
           texto='¡Este instrumento era basura! En Cateura, Paraguay, los chicos tocan con violines y guitarras hechos de latas, caños y tapitas, sacados de un basural. Los arma un reciclador, y los dirige Favio Chávez. ¡Llegaron a abrir los shows de Metallica! ¿Vos con qué harías una guitarra?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "LATA + CAÑO + TENEDOR", COLOR)
    k = P.paso(t, TT, "x", dur=1.0)
    e = 1 - k
    f = P.giro(150 - 40 * e, 222, 1, 0)
    tp.rect(*f(-92, -72), *f(92, 72), fill=(196, 202, 212), outline=WHITE, w=4, r=10)
    tp.rect(*f(-92, -44), *f(92, 44), fill=(214, 60, 50))
    tp.text(*f(-32, 0), "TOMATE", "arialblack", 21, WHITE)
    for x in (-80, -66, 66, 80):
        tp.line([f(x, -70), f(x, 70)], 3, (150, 158, 170))
    tp.circle(*f(48, 0), 25, fill=(30, 30, 34), outline=(255, 230, 170), w=5)
    x0 = 242 + 28 * e
    y0 = 222 - 70 * e
    tp.rect(x0, y0 - 14, x0 + 176, y0 + 14, fill=(176, 116, 62), outline=WHITE, w=4, r=4)
    for i in range(5):
        tp.line([(x0 + 24 + i * 24, y0 - 12), (x0 + 24 + i * 24, y0 + 12)], 3, (230, 230, 235))
    for i, c in enumerate(((60, 150, 230), (250, 200, 60), (80, 190, 110), (230, 80, 70))):
        a = x0 + 126 + (i % 2) * 34
        b = y0 + (-28 if i < 2 else 28) + (90 if i >= 2 else -14) * e
        q = t * 3 * e + i
        tp.circle(a, b, 14, fill=c, outline=WHITE, w=3)
        tp.line([(a - 7 * math.cos(q), b - 7 * math.sin(q)), (a + 7 * math.cos(q), b + 7 * math.sin(q))], 3, WHITE)
    g = P.giro(78 - 20 * e, 222 + 100 * e, 1, 90 + 200 * e)
    tp.line([g(0, 34), g(0, -4)], 8, (222, 226, 234))
    for d in (-9, -3, 3, 9):
        tp.line([g(d, -8), g(d, -30)], 3.4, (222, 226, 234))
    tp.line([g(-9, -8), g(9, -8)], 5, (222, 226, 234))
    if k > 0.95:
        for i in range(4):
            tp.line([(62, 210 + i * 8), (404, 213 + i * 6)], 2, (250, 250, 220))
        P.notas(tp, t, 90, 380, 190, 90, 4, COLOR)
    tp.text(240, 334, "¡SUENA!" if k > 0.95 else "ARMANDO…", "arialblack", 34, COLOR)


SPEC = P.spec(
    244, "lima", "pop", ['ESTA GUITARRA', 'ERA', 'BASURA'], 'Cateura', 'basura', '¡ERA BASURA!',
    fondos=[(None, 115), ('arma', 80), ('Metallica', 103)],
    poses=[(None, 'señala'), ('basura', 'susto'), ('Cateura', 'explica'), ('arma', 'explica'), ('Metallica', 'festeja'), ('harias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Cateura', 'arma', 'CATEURA,', 'PARAGUAY'), ('arma', 'Metallica', 'LATAS, CAÑOS', 'Y TAPITAS'), ('Metallica', 'harias', 'TOCARON CON', 'METALLICA')],
    preg=('harias', '¿Con qué harías', 'una guitarra?'),
    lado='izq', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Los arma'})
