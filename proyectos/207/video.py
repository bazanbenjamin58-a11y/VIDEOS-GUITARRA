"""207 Por qué zumba tu guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=207, nombre='Por qué zumba tu guitarra', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 58),
           texto='¿Tu guitarra zumba? ¡Buscá en qué lugar! Si zumba al aire, suele ser la cejuela. Si zumba en los primeros trastes, el mástil puede estar muy derecho. Y si zumba en uno solo, puede haber un traste levantado. Anotalo, y se lo decís al luthier. ¿En cuál zumba la tuya?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "BZZZZZ", AC)
    k = P.fase(t, TT, ("b", "c"), 1.5)
    x0, x1 = 40, 440
    tp.rect(x0, 215, x1, 290, fill=(105, 65, 40), r=6)
    tp.rect(x0 - 14, 192, x0 + 6, 290, fill=(245, 240, 225), r=4)
    for f in range(1, 8):
        x = x0 + f * 54
        alto = 12 if f == 5 else 0
        tp.rect(x - 5, 200 - alto, x + 5, 222, fill=(255, 90, 80) if k == 2 and f == 5 else (215, 218, 228), r=4)
    P.vibra(tp, x0, x1, 178, 8, t, 5, (255, 225, 130), 60)
    xz = (x0 - 4, x0 + 54 * 1.6, x0 + 54 * 5)[k]
    for j in range(3):
        a = t * 6 + j * 2.1
        x, y = xz + 34 * math.cos(a) + 20, 128 + 18 * math.sin(a * 1.3)
        for s in (-1, 1):
            tp.ellipse(x + s * 7 - 6, y - 15, x + s * 7 + 6, y + 1, fill=(210, 230, 240))
        tp.ellipse(x - 12, y - 7, x + 12, y + 8, fill=(255, 200, 60), outline=(40, 30, 20), w=3)
    tp.poly([(xz - 13, 318), (xz + 13, 318), (xz, 296)], fill=(255, 90, 80))
    P.tit(tp, w, ("CEJUELA", "MÁSTIL", "UN TRASTE")[k], TIZA, y=345, m=32)


SPEC = P.spec(
    207, "pizarra", "blues", ['¿TU GUITARRA', 'ZUMBA?', 'ESCUCHÁ DÓNDE'], 'aire', 'lugar', '¡TRES PISTAS!',
    fondos=[(None, 88), ('aire', 121), ('Anotalo', 96)],
    poses=[(None, 'señala'), ('lugar', 'susto'), ('aire', 'explica'), ('primeros', 'explica'), ('Anotalo', 'festeja'), ('tuya', 'señala')],
    dibujo=dibujo,
    tarjetas=[('aire', 'primeros', 'AL AIRE:', 'LA CEJUELA'), ('primeros', 'levantado', 'PRIMEROS TRASTES:', 'EL MÁSTIL'), ('levantado', 'tuya', 'EN UNO SOLO:', 'ESE TRASTE')],
    preg=('tuya', '¿En cuál zumba', 'la tuya?'),
    lado='der', transicion='persiana', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'primeros trastes', 'c': 'en uno solo'})
