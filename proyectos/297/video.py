"""297 Un tema en una sola cuerda."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=297, nombre='Un tema en una sola cuerda', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 66),
           texto='¡Un chico le pidió un tema en una sola cuerda! Dick Dale se acordó de una melodía que tocaban sus tíos libaneses, la aceleró al máximo, y salió Misirlou, la de Pulp Fiction. Tocaba tan fuerte que quemó casi cincuenta parlantes, ¡y Fender le armó un equipo nuevo! ¿La ubicás?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "MISIRLOU", AC)
    x, y = 4 * math.sin(t * 43), 3 * math.sin(t * 57)
    tp.rect(140 + x, 96 + y, 340 + x, 300 + y, fill=(70, 62, 58), outline=TINTA, w=6, r=12)
    tp.rect(152 + x, 108 + y, 328 + x, 288 + y, fill=(206, 190, 150), r=6)
    k = 1 + 0.09 * math.sin(t * 34)
    for dx in (196, 284):
        for dy in (154, 242):
            tp.circle(dx + x, dy + y, 38 * k, fill=(54, 50, 54), outline=TINTA, w=5)
            tp.circle(dx + x, dy + y, 24 * k, outline=(110, 104, 108), w=4)
            tp.circle(dx + x, dy + y, 11 * k, fill=(150, 144, 150))
    for j in range(6):
        u = (t * 0.6 + j / 6) % 1
        s = 1 if j % 2 else -1
        tp.circle(240 + s * (74 + 40 * u), 104 - 44 * u + 10 * math.sin(j + t * 3), 8 + 15 * u, fill=P.lerp3((120, 120, 128), CARD, u))
    P.vibra(tp, 24, 132, 200, 26, t, 6, (226, 70, 50), 60)
    P.vibra(tp, 348, 456, 200, 26, t + 1, 6, (226, 70, 50), 60)
    for j, c in enumerate(((104, 188, 240), (56, 140, 220), (28, 96, 186))):
        yb = 306 + j * 18
        tp.poly([(22, 362)] + [(22 + i * 14.5, yb + 9 * math.sin(i * 0.62 + t * (3 + j) + j * 2)) for i in range(31)] + [(457, 362)], fill=c)


SPEC = P.spec(
    297, "azul", "rock", ['LE PIDIERON UN', 'TEMA EN UNA', 'SOLA CUERDA'], 'Dick', 'cuerda', '¡UNA SOLA!',
    fondos=[(None, 92), ('tios', 123), ('fuerte', 103)],
    poses=[(None, 'señala'), ('cuerda', 'susto'), ('Dick', 'explica'), ('salio', 'festeja'), ('quemo', 'susto'), ('ubicas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Dick', 'salio', 'UNA MELODÍA ÁRABE', 'A TODA VELOCIDAD'), ('salio', 'Tocaba tan', 'MISIRLOU:', 'LA DE PULP FICTION'), ('Tocaba tan', 'ubicas', 'QUEMÓ CASI', '50 PARLANTES')],
    preg=('ubicas', '¿La', 'ubicás?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
