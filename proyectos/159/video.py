"""159 Stradivari también hacía guitarras."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=159, nombre='Stradivari también hacía guitarras', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 62),
           texto='El del violín más famoso del mundo… ¡también hacía guitarras! Antonio Stradivari construyó varias, y sobreviven muy pocas. Una sola se puede tocar todavía: la Sabionari, de mil seiscientos setenta y nueve. ¡Tiene más de trescientos años! ¿Te animarías a agarrarla?')


def dibujo(tp, w, h, t, ki):
    tp.text(w / 2, 46, "LA SABIONARI", "arialblack", 42, AC)
    guitar(tp, 140, 205, 0.6, 90 + 2 * math.sin(t * 2), "criolla")
    n = 1679
    tp.rect(100, 280, 380, 350, fill=AC, r=16)
    tp.text(w / 2, 315, "AÑO " + str(n), "arialblack", 42, WHITE)
    for j in range(5):
        q = t * 1.5 + j * 1.26
        b = 5 + 4 * math.sin(t * 5 + j)
        tp.circle(240 + 200 * math.cos(q), 190 + 80 * math.sin(q), max(2, b), fill=COLOR)


SPEC = P.spec(
    159, "azul", "folk", ['STRADIVARI', 'TAMBIÉN HIZO', 'GUITARRAS'], 'Antonio', 'tambien', '¡GUITARRAS!',
    fondos=[(None, 80), ('Una', 91), ('anos', 88)],
    poses=[(None, 'señala'), ('tambien', 'festeja'), ('Antonio', 'explica'), ('sola', 'explica'), ('anos', 'susto'), ('animarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Antonio', 'sola', 'HIZO VARIAS', 'QUEDAN MUY POCAS'), ('sola', 'trescientos', 'UNA SOLA SE PUEDE', 'TOCAR TODAVÍA'), ('trescientos', 'animarias', 'TIENE MÁS DE', '300 AÑOS')],
    preg=('animarias', '¿Te animarías', 'a agarrarla?'),
    lado='der', transicion='fundido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
