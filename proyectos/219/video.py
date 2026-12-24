"""219 La marca japonesa con apellido español."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=219, nombre='La marca japonesa con apellido español', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 58),
           texto='Ibanez es una marca japonesa… ¡con apellido español! Salvador Ibáñez hacía guitarras en Valencia. En mil novecientos veintinueve, una empresa de Japón empezó a importarlas, y unos años después fabricó las suyas… ¡con el mismo apellido! Eso sí: en el viaje perdió la eñe. ¿Vos lo sabías?')


def dibujo(tp, w, h, t, ki):
    k = P.paso(t, TT, "x")
    P.tit(tp, w, "VALENCIA" if k < 0.5 else "JAPÓN", TINTA)
    x = [70, 134, 208, 284, 356, 420]
    for a, ch in zip(x, "IBANEZ"):
        tp.text(a, 176, ch, "arialblack", 80, AC)
    f = P.giro(x[2] + 6, 116 + 200 * k * k, 1, 260 * k)
    if k < 0.97:
        tp.line([f(-8, 9), f(10, -9)], 11, TINTA)
        f = P.giro(x[3], 114 + 205 * k * k, 1, -200 * k)
        tp.line([f(-26 + i * 4.4, 7 * math.sin(i * 0.56 + 3.3)) for i in range(13)], 10, TINTA)
    guitar(tp, 128, 292, 0.36, 90, "electrica")
    if k >= 0.5:
        r = 34 * min(1, (k - 0.5) * 4)
        tp.rect(370, 240, 456, 300, fill=WHITE, outline=TINTA, w=4, r=5)
        tp.circle(413, 270, r * 0.62, fill=(205, 30, 50))
    else:
        tp.rect(370, 240, 456, 300, fill=(250, 200, 40), outline=TINTA, w=4, r=5)
        for i in range(4):
            tp.rect(374, 246 + i * 14, 452, 252 + i * 14, fill=(205, 30, 45))


SPEC = P.spec(
    219, "rojo", "rock", ['IBANEZ: JAPONESA', 'CON APELLIDO', 'ESPAÑOL'], 'Salvador', 'espanol', '¡ESPAÑOL!',
    fondos=[(None, 98), ('importarlas', 126), ('fabrico', 119)],
    poses=[(None, 'señala'), ('espanol', 'susto'), ('Salvador', 'explica'), ('importarlas', 'explica'), ('fabrico', 'festeja'), ('sabias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Salvador', 'importarlas', 'SALVADOR IBÁÑEZ', 'LUTHIER DE VALENCIA'), ('importarlas', 'viaje', 'JAPÓN LAS IMPORTÓ', 'Y COPIÓ EL NOMBRE'), ('viaje', 'sabias', 'EN EL VIAJE', 'PERDIÓ LA EÑE')],
    preg=('sabias', '¿Vos lo', 'sabías?'),
    lado='der', transicion='persiana', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'empresa'})
