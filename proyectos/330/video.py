"""330 La madre del MP3."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=330, nombre='La madre del MP3', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 64),
           texto="¡El MP3 se ajustó con la voz de una cantante! Karlheinz Brandenburg, uno de sus creadores, lo probaba con Tom's Diner, de Suzanne Vega, que es a capela. Al principio sonaba horrible. Lo corrigió una y otra vez, hasta que la voz sonó natural. ¡Por eso le dicen la madre del MP3! ¿Usabas MP3?")


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡A COMPRIMIR!", AC)
    u = P.ida_vuelta(t, 0.7, 0.7)
    ax, ay = 156 - 62 * u, 92 - 62 * u
    cx, cy = 240, 226
    te = 3 * math.sin(t * 60) if 0.05 < u < 0.95 else 0
    tp.rect(cx - ax + te, cy - ay, cx + ax + te, cy + ay, fill=P.lerp3((66, 110, 190), (236, 120, 50), u), outline=WHITE, w=5, r=12)
    if u < 0.6:
        n = 19
        for i in range(n):
            x = cx - ax + 20 + i * (2 * ax - 40) / (n - 1)
            a = (ay - 18) * (0.25 + 0.75 * abs(math.sin(i * 1.1 + t * 5)))
            tp.line([(x + te, cy - a), (x + te, cy + a)], 7, (220, 234, 255))
    else:
        tp.text(cx + te, cy, "MP3", "arialblack", 44, WHITE)
    for s in (-1, 1):
        y = cy + s * (ay + 14)
        tp.rect(cx - 128, y - 11, cx + 128, y + 11, fill=(120, 126, 142), outline=(12, 14, 20), w=4, r=5)
        x = cx + s * (ax + 14)
        tp.rect(x - 11, cy - 58, x + 11, cy + 58, fill=(120, 126, 142), outline=(12, 14, 20), w=4, r=5)
    for s in (-1, 1):
        tp.line([(cx, cy + s * (ay + 25)), (cx, cy + s * 134)], 13, (170, 176, 192))
        if ax + 25 < 196:
            tp.line([(cx + s * (ax + 25), cy), (cx + s * 200, cy)], 13, (170, 176, 192))
    if u > 0.85:
        P.notas(tp, t, 74, 406, 160, 92, 4, AC, 0.7)


SPEC = P.spec(
    330, "oro", "pop", ['EL MP3 SE HIZO', 'CON LA VOZ DE', 'UNA CANTANTE'], 'Karlheinz', 'cantante', '¡CON SU VOZ!',
    fondos=[(None, 111), ('Al principio', 141), ('Por eso', 102)],
    poses=[(None, 'señala'), ('cantante', 'susto'), ('Karlheinz', 'explica'), ('Al principio', 'explica'), ('Por eso', 'festeja'), ('Usabas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Karlheinz', 'Al principio', 'LO PROBABAN CON', "TOM'S DINER"), ('Al principio', 'Por eso', 'AL PRINCIPIO', 'SONABA HORRIBLE'), ('Por eso', 'Usabas', 'SUZANNE VEGA:', 'MADRE DEL MP3')],
    preg=('Usabas', '¿Usabas', 'MP3?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
