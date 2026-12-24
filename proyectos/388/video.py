"""388 El sonido que salió por un micrófono caído."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=388, nombre='El sonido que salió por un micrófono caído', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 66),
           texto='¡Uno de los sonidos de guitarra más buscados salió de unos micrófonos mal puestos! Dire Straits grababa Money for Nothing. El productor, Neil Dorfsman, no había terminado de acomodarlos, y uno apuntaba al piso. Iba a corregirlo, y le gritaron: ¡no toques nada! Después intentaron copiarlo, y nunca pudieron. ¿Qué error te salió genial?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡NO TOQUES NADA!", AC, m=42)
    g = abs(math.sin(t * 7))
    tp.rect(52, 116, 236, 330, fill=(40, 40, 46), outline=TIZA, w=5, r=12)
    tp.rect(64, 128, 224, 164, fill=(200, 176, 120), r=4)
    for i in range(6):
        tp.circle(80 + i * 25, 146, 8, fill=(40, 40, 46))
        q = -2.2 + i * 0.7
        tp.line([(80 + i * 25, 146), (80 + i * 25 + 7 * math.cos(q), 146 + 7 * math.sin(q))], 3, WHITE)
    for dx in (-40, 40):
        tp.circle(144 + dx, 248, 37, fill=(24, 24, 28), outline=(120, 120, 128), w=3)
        tp.circle(144 + dx, 248, 24 + 3 * g, fill=(56, 56, 62))
        tp.circle(144 + dx, 248, 10 + 2 * g, fill=(130, 130, 138))
    tp.line([(48, 340), (440, 340)], 6, (190, 150, 100))
    for k in range(4):
        r = 24 + (t * 90 + k * 42) % 168
        if 236 + r < 420:
            tp.line([(236 + r * math.cos(q) * 0.96, 248 + r * math.sin(q) * 0.7) for q in [math.radians(a) for a in range(-32, 33, 8)]], 5, P.lerp3(AC, CARD, r / 192))
    tp.line([(402, 340), (402, 176), (346, 206)], 8, (170, 176, 190))
    tp.poly([(374, 344), (430, 344), (420, 330), (384, 330)], fill=(170, 176, 190))
    f = P.giro(346, 206, 1, 200 + 3 * math.sin(t * 2.3))
    tp.line([f(0, 0), f(0, -46)], 21, (60, 64, 76))
    tp.circle(*f(0, -56), 20, fill=(150, 156, 170), outline=(24, 34, 28), w=4)
    for d in (-8, 0, 8):
        tp.line([f(-14, -56 + d), f(14, -56 + d)], 2, (90, 96, 110))
    k = 0.5 + 0.5 * math.sin(t * 6)
    x, y = f(0, -92)
    tp.poly([(x - 11, y - 6 + 6 * k), (x + 11, y - 6 + 6 * k), (x, y + 12 + 6 * k)], fill=(255, 100, 90))


SPEC = P.spec(
    388, "pizarra", "rock", ['EL MEJOR SONIDO', 'SALIÓ POR', 'ACCIDENTE'], 'Dire', 'mal', '¡AL PISO!',
    fondos=[(None, 87), ('Iba a', 117), ('Despues', 96)],
    poses=[(None, 'señala'), ('mal', 'susto'), ('Dire', 'explica'), ('Iba a', 'susto'), ('Despues', 'explica'), ('Que error', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Dire', 'Iba a', 'MONEY FOR', 'NOTHING'), ('Iba a', 'Despues', '¡NO TOQUES', 'NADA!'), ('Despues', 'Que error', 'NUNCA PUDIERON', 'REPETIRLO')],
    preg=('Que error', '¿Qué error te', 'salió genial?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
