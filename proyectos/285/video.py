"""285 El dedo que no podés levantar."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=285, nombre='El dedo que no podés levantar', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 56),
           texto='¡Te apuesto a que no podés levantar este dedo! Apoyá la mano en la mesa, doblá el dedo mayor para adentro, y probá levantar el anular. ¿Viste? Sus tendones están conectados con los del vecino. Por eso el anular cuesta tanto en la guitarra. No sos vos, es tu mano. ¿Te salió?')


def dibujo(tp, w, h, t, ki):
    orden = (("PULGAR", 0), ("ÍNDICE", 1), ("MEÑIQUE", 4), ("ANULAR", 3))
    i = int(t * 1.05 + 3) % 4
    u = (t * 1.05) % 1
    nom, cual = orden[i]
    mal = cual == 3
    P.tit(tp, w, "ANULAR: ¡NO SUBE!" if mal else nom + ": SUBE", ROJO if mal else (40, 150, 80), m=40)
    tp.rect(24, 300, 456, 362, fill=(196, 140, 90), r=8)
    tp.line([(24, 302), (456, 302)], 7, TINTA)
    pi, so = (240, 192, 152), (206, 150, 112)
    base = ((150, 262), (182, 214), (222, 204), (262, 208), (298, 224))
    pun = ((96, 206), (160, 116), (222, 176), (274, 104), (330, 140))
    f_ = lambda a, b, k: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
    tp.poly([(158, 322), (150, 262), (166, 214), (222, 196), (292, 210), (312, 244), (304, 322)], fill=pi, outline=TINTA, w=5)
    for j in range(5):
        a, b = base[j], pun[j]
        g = 34 if j else 32
        dy = 0
        if j == cual:
            if mal:
                b = (b[0] + 4 * math.sin(t * 46), b[1])
            else:
                dy = -20 * math.sin(math.pi * min(1, u * 1.3))
        b = (b[0], b[1] + dy)
        if j == 2:
            tp.circle(222, 206, 21, fill=so, outline=TINTA, w=5)
            continue
        c = (255, 150, 140) if (j == cual and mal) else ((180, 230, 170) if j == cual else pi)
        tp.line([a, b], g + 9, TINTA)
        tp.line([a, b], g, c)
        e = f_(a, b, 0.96)
        tp.circle(e[0], e[1], g * 0.3, fill=(255, 226, 206))
    tp.poly([(170, 320), (164, 262), (180, 226), (222, 212), (282, 220), (298, 248), (292, 320)], fill=pi)
    tp.circle(222, 214, 18, fill=so, outline=TINTA, w=4)
    x, y = 400, 200
    if mal:
        for s in (-1, 1):
            tp.line([(x - 28, y - s * 28), (x + 28, y + s * 28)], 15, ROJO)
    else:
        tp.line([(x - 32, y + 2), (x - 8, y + 26), (x + 34, y - 28)], 15, (40, 150, 80))


SPEC = P.spec(
    285, "naranja", "pop", ['TE APUESTO A QUE', 'NO LEVANTÁS', 'ESTE DEDO'], 'Apoya', 'levantar', '¡PROBÁ AHORA!',
    fondos=[(None, 114), ('tendones', 111), ('guitarra', 86)],
    poses=[(None, 'señala'), ('levantar', 'festeja'), ('Apoya', 'explica'), ('Viste', 'susto'), ('tendones', 'explica'), ('No sos', 'festeja'), ('salio', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Apoya', 'Viste', 'DOBLÁ EL MAYOR', 'Y APOYÁ LA MANO'), ('Viste', 'No sos', 'LOS TENDONES', 'ESTÁN CONECTADOS'), ('No sos', 'salio', 'NO SOS VOS:', 'ES TU MANO')],
    preg=('salio', '¿Te salió', 'levantarlo?'),
    lado='izq', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
