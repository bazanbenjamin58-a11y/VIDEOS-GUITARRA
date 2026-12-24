"""249 Fue a alquilar una guitarra y se la regalaron."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=249, nombre='Fue a alquilar una guitarra y se la regalaron', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 60),
           texto='¡Fue a alquilar una guitarra, y se la regalaron! Andrés Segovia era un pibe, y necesitaba una buena para tocar en Madrid. El luthier Ramírez lo escuchó probarla… ¡y se la dio! Hoy está en el museo más grande de Nueva York. ¿Vos se la hubieras dado?')


def dibujo(tp, w, h, t, ki):
    k = P.paso(t, TT, "x")
    P.tit(tp, w, "PARA ALQUILAR" if k < 0.5 else "¡TE LA REGALO!", (120, 100, 84) if k < 0.5 else AC)
    tp.poly([(150, 84), (330, 84), (366, 330), (114, 330)], fill=(255, 238, 200))
    tp.rect(120, 324, 360, 356, fill=(196, 140, 84), outline=TINTA, w=5, r=5)
    guitar(tp, 240, 268, 0.4, 0, "criolla")
    for x in (52, 428):
        tp.line([(x, 352), (x, 262)], 10, (222, 170, 60))
        tp.circle(x, 256, 11, fill=(222, 170, 60), outline=TINTA, w=3)
        tp.ellipse(x - 20, 344, x + 20, 358, fill=(180, 130, 40), outline=TINTA, w=3)
    for a, b in ((52, 120), (360, 428)):
        tp.line([(a + (b - a) * i / 10, 272 + 26 * math.sin(math.pi * i / 10)) for i in range(11)], 8, (190, 40, 44))
    s = abs(1 - 2 * k)
    f = P.giro(300, 196, 1, 12 + 6 * math.sin(t * 3))
    tp.line([(252, 158), f(-46, 0)], 3, TINTA)
    c = (240, 236, 226) if k < 0.5 else (255, 200, 70)
    tp.poly([f(-52, 0), f(-32, -30 * s), f(98, -30 * s), f(98, 30 * s), f(-32, 30 * s)], fill=c, outline=TINTA, w=4)
    if s > 0.35:
        tp.text(*f(36, 0), "ALQUILER" if k < 0.5 else "REGALO", "arialblack", 21 * s, TINTA)


SPEC = P.spec(
    249, "naranja", "folk", ['FUE A ALQUILAR', 'UNA GUITARRA Y SE', 'LA REGALARON'], 'Andres', 'regalaron', '¡REGALADA!',
    fondos=[(None, 80), ('museo', 95), ('hubieras', 91)],
    poses=[(None, 'señala'), ('regalaron', 'festeja'), ('Andres', 'explica'), ('luthier', 'explica'), ('museo', 'festeja'), ('hubieras', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Andres', 'luthier', 'ANDRÉS SEGOVIA,', 'UN PIBE DE 19'), ('luthier', 'Hoy', 'RAMÍREZ LO ESCUCHÓ', 'Y SE LA DIO'), ('Hoy', 'hubieras', 'HOY ESTÁ EN EL', 'MUSEO MET')],
    preg=('hubieras', '¿Vos se la', 'hubieras dado?'),
    lado='der', transicion='barrido', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'se la dio'})
