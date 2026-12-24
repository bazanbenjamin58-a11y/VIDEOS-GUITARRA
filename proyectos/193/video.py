"""193 La iglesia que apagó la banda."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=193, nombre='La iglesia que apagó la banda', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 56),
           texto='Una iglesia sacó la banda y el sonido… ¡y quedaron solo las voces! Pasó en Inglaterra, en los años noventa. Sentían que la música tapaba lo importante. En ese silencio, Matt Redman escribió The Heart of Worship. Los instrumentos volvieron, pero ya no era igual. ¿Vos cantarías sin banda?')


def dibujo(tp, w, h, t, ki):
    u = 4 * P.paso(t, TT, "x", "y")
    off = u > 1.4
    P.tit(tp, w, "SOLO LAS VOCES" if off else "CON TODO", AC)
    g = (52, 56, 72)
    guitar(tp, 90, 197, 0.2, 0, "acustica")
    tp.circle(240, 168, 46, fill=g if off else (225, 60, 70), outline=(120, 126, 146), w=5)
    tp.circle(240, 168, 32, fill=(70, 74, 92) if off else (246, 246, 250))
    tp.rect(355, 105, 430, 225, fill=g if off else (90, 70, 60), outline=(120, 126, 146), w=5, r=6)
    for y in (140, 192):
        tp.circle(392, y, 21, fill=(34, 36, 48), outline=(120, 126, 146), w=4)
    if off:
        for x in (90, 240, 392):
            tp.line([(x - 40, 116), (x + 40, 214)], 9, (255, 80, 90))
            tp.line([(x - 40, 214), (x + 40, 116)], 9, (255, 80, 90))
    for i in range(6):
        x = 65 + i * 70
        b = 4 * abs(math.sin(t * 4 + i))
        tp.circle(x, 300 - b, 24, fill=(236, 188, 150), outline=(20, 22, 32), w=4)
        for s in (-1, 1):
            tp.circle(x + s * 8, 295 - b, 3, fill=(20, 22, 32))
        tp.ellipse(x - 7, 306 - b, x + 7, 310 + (8 if off else 1) * abs(math.sin(t * 6 + i)) - b + 2, fill=(140, 40, 50))
        tp.poly([(x - 30, 356), (x - 22, 326 - b), (x + 22, 326 - b), (x + 30, 356)], fill=((70, 150, 220), (90, 180, 110), (225, 150, 60))[i % 3])


SPEC = P.spec(
    193, "cian", "lofi", ['UNA IGLESIA', 'APAGÓ LA BANDA', 'Y PASÓ ESTO'], 'Inglaterra', 'voces', '¡SOLO VOCES!',
    fondos=[(None, 81), ('Inglaterra', 101), ('Redman', 107)],
    poses=[(None, 'señala'), ('voces', 'susto'), ('Inglaterra', 'explica'), ('silencio', 'explica'), ('Heart', 'festeja'), ('cantarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Inglaterra', 'silencio', 'LA MÚSICA TAPABA', 'LO IMPORTANTE'), ('silencio', 'volvieron', 'NACIÓ THE HEART', 'OF WORSHIP'), ('volvieron', 'cantarias', 'LA BANDA VOLVIÓ,', 'PERO DISTINTO')],
    preg=('cantarias', '¿Cantarías', 'sin banda?'),
    lado='der', transicion='fundido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'quedaron solo', 'y': 'instrumentos'})
