"""147 Su guitarra tiene un agujero."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=147, nombre='Su guitarra tiene un agujero', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 60),
           texto='Su guitarra tiene un agujero… ¡y no la cambia por nada! Es Trigger, la guitarra de Willie Nelson. La compró sin verla y la toca desde hace más de cincuenta años. De tanto tocar, le abrió la madera. ¿Vos la mandarías a arreglar?')


def dibujo(tp, w, h, t, ki):
    tp.text(w / 2, 46, "TRIGGER", "arialblack", 46, AC)
    T_ = guitar(tp, 140, 220, 0.78, 90, "criolla")
    hx, hy = T_([(48, 2)])[0]
    pts = [(hx + (24 + 5 * math.sin(i * 2.7)) * math.cos(i * math.pi / 8), hy + (17 + 4 * math.cos(i * 3.1)) * math.sin(i * math.pi / 8)) for i in range(16)]
    tp.poly(pts, fill=(34, 20, 16))
    r = 42 + 5 * math.sin(t * 6)
    tp.circle(hx, hy, r, outline=ROJO, w=7)
    tp.line([(330, 325), (hx + r + 4, hy + 24)], 7, ROJO)
    tp.text(345, 342, "¡EL AGUJERO!", "arialblack", 28, TINTA)


SPEC = P.spec(
    147, "pizarra", "folk", ['TIENE UN AGUJERO', 'Y NO LA CAMBIA', 'POR NADA'], 'Trigger', 'cambia', '¡NI LOCO!',
    fondos=[(None, 130), ('compro', 106), ('tocar', 93)],
    poses=[(None, 'señala'), ('cambia', 'susto'), ('Trigger', 'explica'), ('compro', 'explica'), ('tocar', 'explica'), ('mandarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Trigger', 'compro', 'SE LLAMA TRIGGER', 'Y ES DE WILLIE NELSON'), ('compro', 'tocar', 'LA COMPRÓ SIN VERLA', 'POR 750 DÓLARES'), ('tocar', 'mandarias', 'MÁS DE 50 AÑOS', 'GASTANDO LA MADERA')],
    preg=('mandarias', '¿Vos la mandarías', 'a arreglar?'),
    lado='der', transicion='circulo', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
