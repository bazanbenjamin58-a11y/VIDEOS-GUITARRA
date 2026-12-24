"""316 El instrumento de Benjamin Franklin."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=316, nombre='El instrumento de Benjamin Franklin', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 54),
           texto='¡Benjamin Franklin, el del pararrayos, también inventó un instrumento! Vio a un músico tocar copas con agua, y se le ocurrió apilar los vidrios en un eje que gira. Con el dedo mojado, suena como un fantasma. ¡Hasta Mozart escribió para él! ¿Probaste hacer sonar una copa?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "ARMÓNICA DE VIDRIO", AC)
    cy = 226
    for x in (62, 418):
        tp.line([(x, cy), (x - 16, 356)], 9, (150, 104, 66))
        tp.line([(x, cy), (x + 16, 356)], 9, (150, 104, 66))
    tp.line([(44, cy), (436, cy)], 9, (196, 160, 90))
    N = 13
    act = int(t * 1.6) % N
    for i in range(N):
        x = 96 + i * 25
        ry = 92 - i * 4.6
        on = i == act
        tp.ellipse(x - 21, cy - ry, x + 21, cy + ry, fill=(150, 236, 255) if on else P.lerp3((60, 120, 150), (100, 170, 196), i / N), outline=(226, 250, 255) if on else (150, 210, 230), w=5 if on else 3)
        q = t * 5 + i * 0.7
        for d in (0, math.pi):
            if math.cos(q + d) > 0:
                tp.circle(x + 6, cy + ry * 0.8 * math.sin(q + d), 4, fill=WHITE)
    tp.line([(84, cy), (430, cy)], 5, (255, 214, 120))
    q = t * 5
    tp.line([(436, cy), (436 + 18 * math.cos(q), cy + 30 * math.sin(q))], 8, (196, 160, 90))
    x, y = 96 + act * 25, cy - (92 - act * 4.6)
    tp.poly([(x - 12, 84), (x - 13, y - 14), (x, y + 1), (x + 13, y - 14), (x + 12, 84)], fill=(236, 188, 150), outline=(20, 24, 34), w=4)
    for j in range(3):
        u = (t * 0.9 + j / 3) % 1
        tp.circle(x, y, 10 + 34 * u, outline=P.lerp3(AC, CARD, u), w=4)


SPEC = P.spec(
    316, "cian", "vals", ['FRANKLIN TAMBIÉN', 'INVENTÓ UN', 'INSTRUMENTO'], 'Vio', 'instrumento', '¡DE VIDRIO!',
    fondos=[(None, 111), ('Con el dedo', 132), ('Hasta', 90)],
    poses=[(None, 'señala'), ('instrumento', 'susto'), ('Vio', 'explica'), ('Con el dedo', 'explica'), ('Hasta', 'festeja'), ('Probaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Vio', 'Con el dedo', 'COPAS DE VIDRIO', 'EN UN EJE QUE GIRA'), ('Con el dedo', 'Hasta', 'SE TOCA CON EL', 'DEDO MOJADO'), ('Hasta', 'Probaste', 'HASTA MOZART', 'ESCRIBIÓ PARA ÉL')],
    preg=('Probaste', '¿Probaste hacer', 'sonar una copa?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
