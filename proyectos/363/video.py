"""363 El que escuchó la fiesta desde afuera."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=363, nombre='El que escuchó la fiesta desde afuera', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 66),
           texto='¡La parábola del hijo pródigo tiene música! Cuando el menor vuelve a casa, el papá arma una fiesta. El mayor viene del campo, y antes de ver nada, escucha la música y los bailes. Se enoja, y no quiere entrar. ¡Y el papá sale a buscarlo también a él! ¿Vos entrarías a la fiesta?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "LUCAS 15:25", AC)
    tp.rect(24, 84, 456, 330, fill=(58, 60, 110))
    for j in range(10):
        tp.circle(46 + (j * 97) % 396, 98 + (j * 31) % 60, 2 + math.sin(t * 4 + j), fill=(255, 246, 210))
    tp.rect(24, 326, 456, 356, fill=(90, 130, 80))
    b = 2.5 * math.sin(t * 8)
    tp.poly([(40, 330), (40, 184), (154, 122 - b), (268, 184), (268, 330)], fill=(236, 206, 150), outline=TINTA, w=5)
    tp.poly([(28, 190), (154, 112 - b), (280, 190), (268, 200), (154, 132 - b), (40, 200)], fill=(190, 90, 60), outline=TINTA, w=4)
    c = ((255, 220, 110), (255, 170, 110), (170, 226, 140))[int(t * 4) % 3]
    tp.rect(64, 212, 178, 290, fill=c, outline=TINTA, w=5)
    for i, x in enumerate((88, 120, 152)):
        y = 292 - 9 * abs(math.sin(t * 6 + i))
        tp.circle(x, y - 48, 11, fill=(60, 40, 60))
        tp.poly([(x - 13, 288), (x - 10, y - 36), (x + 10, y - 36), (x + 13, 288)], fill=(60, 40, 60))
        for s in (-1, 1):
            tp.line([(x + s * 8, y - 32), (x + s * 17, y - 56 - 6 * math.sin(t * 9 + i * s))], 5, (60, 40, 60))
    tp.rect(202, 224, 246, 330, fill=(255, 230, 140), outline=TINTA, w=4)
    P.notas(tp, t, 200, 330, 190, 96, 4, (255, 214, 110), 0.8)
    d = P.ida_vuelta(t, 0.8, 1.0)
    P.monigote(tp, 276 + 40 * d, 344, 1.0, (120, 70, 150), pelo=(236, 236, 236), brazos=(50, 100), boca=0.3, pant=(120, 70, 150))
    P.monigote(tp, 410, 344, 1.1, (90, 140, 90), pelo=(60, 36, 24), brazos=(26, 26), pant=(90, 100, 120))
    tp.rect(376, 268, 444, 284, fill=(70, 116, 72), outline=TINTA, w=3, r=7)


SPEC = P.spec(
    363, "naranja", "folk", ['EL HIJO PRÓDIGO', 'TIENE MÚSICA:', '¿LA ESCUCHASTE?'], 'Cuando', 'musica', '¡HAY FIESTA!',
    fondos=[(None, 110), ('El mayor', 139), ('Y el papa', 162)],
    poses=[(None, 'señala'), ('musica', 'susto'), ('Cuando', 'explica'), ('El mayor', 'explica'), ('Y el papa', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Cuando', 'El mayor', 'VOLVIÓ EL', 'HIJO MENOR'), ('El mayor', 'Y el papa', 'ESCUCHA LA MÚSICA', 'Y NO ENTRA'), ('Y el papa', 'Vos', 'EL PAPÁ LO SALE', 'A BUSCAR')],
    preg=('Vos', '¿Vos entrarías', 'a la fiesta?'),
    lado='der', transicion='fundido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
