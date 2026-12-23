"""222 La guitarra que pagaron los amigos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=222, nombre='La guitarra que pagaron los amigos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 60),
           texto='¡No le alcanzaba para esta guitarra! Costaba trescientos cincuenta dólares, y Stevie Ray Vaughan la vio en una casa de empeño. Entonces su esposa juntó a los amigos: pusieron cincuenta cada uno, y se la regalaron. Esa misma noche le compuso un tema, Lenny. ¿A vos quién te regaló la tuya?')


def dibujo(tp, w, h, t, ki):
    u = (t * 0.62) % 1.35
    n = min(7, int(u * 8))
    P.tit(tp, w, "$ %d" % (50 * n) if n < 7 else "¡LLEGARON!", AC if n < 7 else (30, 150, 80))
    guitar(tp, 366, 262, 0.38, 14, "electrica")
    if n == 7:
        P.corazon(tp, 296, 140 + 6 * math.sin(t * 6), 30, (225, 50, 80))
    for i in range(n):
        f = P.giro(146 + (6 if i % 2 else -6), 318 - i * 22, 1, (i * 37) % 13 - 6)
        tp.poly([f(-72, -20), f(72, -20), f(72, 20), f(-72, 20)], fill=(150, 205, 160), outline=TINTA, w=4)
        tp.circle(*f(0, 0), 13, fill=(215, 238, 214))
        tp.text(*f(0, 0), "50", "arialblack", 17, TINTA)
    if n < 7:
        v = (u * 8) % 1
        y = 90 + (318 - n * 22 - 90) * v * v
        f = P.giro(146 + 34 * (1 - v), y, 1, 40 * (1 - v))
        tp.poly([f(-72, -20), f(72, -20), f(72, 20), f(-72, 20)], fill=(170, 220, 178), outline=TINTA, w=4)
        tp.text(*f(0, 0), "50", "arialblack", 20, TINTA)


SPEC = P.spec(
    222, "turquesa", "blues", ['NO LE ALCANZABA', 'PARA ESTA', 'GUITARRA'], 'Costaba', 'alcanzaba', '¡350 DÓLARES!',
    fondos=[(None, 88), ('esposa', 102), ('noche', 89)],
    poses=[(None, 'señala'), ('alcanzaba', 'susto'), ('Costaba', 'explica'), ('esposa', 'festeja'), ('noche', 'explica'), ('quien', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Costaba', 'esposa', 'STEVIE RAY VAUGHAN', 'NO LLEGABA'), ('esposa', 'noche', '50 CADA UNO', 'ENTRE AMIGOS'), ('noche', 'quien', 'ESA NOCHE ESCRIBIÓ', 'LENNY')],
    preg=('quien', '¿Quién te', 'regaló la tuya?'),
    lado='izq', transicion='fundido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
