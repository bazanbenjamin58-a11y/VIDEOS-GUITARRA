"""257 La guitarra con trastes de Lego."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=257, nombre='La guitarra con trastes de Lego', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 60),
           texto='¡Esta guitarra tiene trastes de Lego! Un guitarrista turco quería tocar notas que no entran en un mástil común. Entonces su hijo, de diez años, le armó uno con ladrillitos, y ahí los trastes se cambian de lugar. ¡Ganaron un premio internacional! ¿Vos con qué armarías la tuya?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "TRASTES QUE SE MUEVEN", AC)
    tp.rect(24, 96, 456, 326, fill=(60, 64, 76), outline=TINTA, w=5, r=8)
    for i in range(12):
        for j in range(6):
            tp.circle(46 + i * 35.4, 116 + j * 38, 8, fill=(80, 85, 100))
    cols = ((226, 50, 46), (250, 200, 40), (40, 130, 220), (60, 170, 80), (240, 130, 40), (240, 240, 244))
    for i in range(5):
        for j in range(6):
            f = (t * 0.5 + i * 0.23 + j * 0.11) % 1
            mv = 35.4 * (smooth(min(1, f * 5)) if f < 0.5 else 1 - smooth(min(1, (f - 0.5) * 5)))
            mv = mv if (i + j) % 3 == 0 else 0
            x, y = 64 + i * 82 + mv, 97 + j * 38
            c = cols[(i * 2 + j) % 6]
            tp.rect(x, y, x + 25, y + 37, fill=c, outline=(24, 26, 34), w=3, r=4)
            tp.circle(x + 12.5, y + 18.5, 8, fill=tuple(min(255, int(v * 1.12 + 14)) for v in c), outline=(24, 26, 34), w=2)
    s = int(t * 2.4) % 6
    u = (t * 2.4) % 1
    for j in range(6):
        P.vibra(tp, 26, 454, 116 + j * 38, 7 * math.exp(-u * 2.4) if j == s else 0, t, 2.2 + j * 0.6, (235, 236, 240))
    tp.text(240, 348, "FA - FA Y MEDIO - FA#" if False else "¡NOTAS NUEVAS!", "arialblack", 26, TINTA)


SPEC = P.spec(
    257, "azul", "pop", ['TRASTES DE', 'LEGO EN UNA', 'GUITARRA'], 'turco', 'Lego', '¡DE LEGO!',
    fondos=[(None, 99), ('hijo', 96), ('premio', 128)],
    poses=[(None, 'señala'), ('Lego', 'festeja'), ('turco', 'explica'), ('hijo', 'explica'), ('premio', 'festeja'), ('armarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('turco', 'hijo', 'BUSCABA NOTAS', 'ENTRE LAS NOTAS'), ('hijo', 'premio', 'SU HIJO DE 10 AÑOS', 'TUVO LA IDEA'), ('premio', 'armarias', 'PREMIO GUTHMAN', '2021')],
    preg=('armarias', '¿Con qué', 'armarías la tuya?'),
    lado='izq', transicion='barrido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
