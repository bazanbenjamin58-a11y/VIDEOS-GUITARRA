"""287 La guitarra con un plato de metal."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=287, nombre='La guitarra con un plato de metal', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 64),
           texto='¿Por qué esta guitarra tiene un plato de metal? ¡Para gritar más fuerte! Adentro lleva un cono de aluminio que trabaja como un parlante, pero sin enchufe. La hicieron los hermanos Dopyera, y la llamaron Dobro: por Dopyera Brothers, y porque en eslovaco significa bueno. ¿La habías visto?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "DOBRO", AC)
    g = 1 + 0.03 * math.sin(t * 9)
    for k in range(4):
        u = (t * 0.9 + k / 4) % 1
        tp.circle(196, 246, 92 + 120 * u, outline=P.lerp3(COLOR, CARD, u), w=6)
    tp.rect(300, 226, 470, 262, fill=(74, 44, 28), outline=TINTA, w=4)
    for i in range(6):
        tp.line([(318 + i * 26, 228), (318 + i * 26, 260)], 3, (226, 214, 180))
    tp.ellipse(212, 158, 336, 334, fill=(150, 78, 38), outline=TINTA, w=5)
    tp.ellipse(62, 138, 262, 354, fill=(150, 78, 38), outline=TINTA, w=5)
    tp.ellipse(214, 163, 330, 329, fill=(150, 78, 38))
    tp.circle(178, 246, 76 * g, fill=(206, 212, 222), outline=TINTA, w=5)
    tp.circle(178, 246, 60 * g, outline=(150, 158, 172), w=4)
    for j in range(8):
        q = j * math.pi / 4 + 0.2
        x, y = 178 + 46 * g * math.cos(q), 246 + 46 * g * math.sin(q)
        f = P.giro(x, y, 1, math.degrees(q))
        tp.poly([f(-13, 0), f(0, -8), f(13, 0), f(0, 8)], fill=(70, 74, 88))
    tp.circle(178, 246, 20 * g, fill=(236, 240, 246), outline=TINTA, w=4)
    q = t * 1.4
    tp.line([(178 + 68 * math.cos(q + j * 0.1), 246 + 68 * math.sin(q + j * 0.1)) for j in range(6)], 7, WHITE)
    for i in range(4):
        P.vibra(tp, 178, 468, 234 + i * 7, 3, t + i, 2.4, (255, 240, 200))
    for s in (-1, 1):
        tp.circle(276, 246 + s * 52, 13, fill=(206, 212, 222), outline=TINTA, w=4)


SPEC = P.spec(
    287, "naranja", "blues", ['ESTA GUITARRA', 'TIENE UN PLATO', 'DE METAL'], 'Adentro', 'fuerte', '¡MÁS FUERTE!',
    fondos=[(None, 110), ('Adentro', 80), ('llamaron', 88)],
    poses=[(None, 'señala'), ('fuerte', 'susto'), ('Adentro', 'explica'), ('hermanos', 'explica'), ('porque', 'festeja'), ('habias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Adentro', 'hermanos', 'UN CONO DE ALUMINIO', 'COMO PARLANTE'), ('hermanos', 'porque', 'DOBRO =', 'DOPYERA BROTHERS'), ('porque', 'habias', 'EN ESLOVACO', 'QUIERE DECIR BUENO')],
    preg=('habias', '¿La habías', 'visto?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
