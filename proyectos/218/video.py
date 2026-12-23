"""218 Le quisieron prohibir hacer guitarras."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=218, nombre='Le quisieron prohibir hacer guitarras', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 60),
           texto='¡Le quisieron prohibir hacer guitarras! En Alemania, los que hacían violines decían que solo ellos podían fabricarlas. Y Martin venía de una familia de carpinteros. ¿Qué hizo? En mil ochocientos treinta y tres agarró todo y se fue a Nueva York. Hoy su marca es leyenda. ¿Vos te hubieras ido?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "POR ORDEN DEL GREMIO", TINTA)
    guitar(tp, 118, 216, 0.29, 0, "criolla")
    r = 82 + 3 * math.sin(t * 5)
    tp.circle(118, 182, r, outline=(196, 40, 34), w=15)
    q = math.radians(45)
    tp.line([(118 - r * math.cos(q), 182 - r * math.sin(q)), (118 + r * math.cos(q), 182 + r * math.sin(q))], 15, (196, 40, 34))
    for i, s in enumerate(("SOLO LOS", "VIOLINEROS", "PUEDEN")):
        tp.text(338, 104 + i * 32, s, "arialblack", 27, TINTA)
    k = (t * 0.8) % 1.6
    z = 1 + max(0, 0.7 - k * 4)
    P.cartel(tp, 338, 216, 196 * z, 50 * z, "PROHIBIDO", (244, 226, 184), (196, 40, 34), -9, 32 * z, (196, 40, 34))
    x = 40 + (t * 46) % 400
    y = 312 + 4 * math.sin(t * 2.6)
    tp.line([(x, y - 6), (x, y - 62)], 5, TINTA)
    tp.poly([(x + 5, y - 60), (x + 40, y - 16), (x + 5, y - 14)], fill=(255, 250, 235), outline=TINTA, w=3)
    tp.poly([(x - 5, y - 52), (x - 28, y - 16), (x - 5, y - 14)], fill=(255, 250, 235), outline=TINTA, w=3)
    tp.poly([(x - 36, y - 8), (x + 44, y - 8), (x + 30, y + 16), (x - 24, y + 16)], fill=(150, 86, 44), outline=TINTA, w=4)
    tp.poly([(22, 356)] + [(22 + i * 21.8, 326 + 5 * math.sin(i * 0.9 + t * 3)) for i in range(21)] + [(458, 356)], fill=(74, 130, 160))


SPEC = P.spec(
    218, "lacre", "vals", ['LE QUISIERON', 'PROHIBIR HACER', 'GUITARRAS'], 'Alemania', 'prohibir', '¡PROHIBIDO!',
    fondos=[(None, 132), ('agarro', 131), ('leyenda', 88)],
    poses=[(None, 'señala'), ('prohibir', 'susto'), ('Alemania', 'explica'), ('carpinteros', 'explica'), ('agarro', 'festeja'), ('leyenda', 'festeja'), ('hubieras', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Alemania', 'carpinteros', 'SOLO PODÍAN LOS', 'VIOLINEROS'), ('carpinteros', 'leyenda', '1833: SE FUE', 'A NUEVA YORK'), ('leyenda', 'hubieras', 'C. F. MARTIN', 'SIGUE HASTA HOY')],
    preg=('hubieras', '¿Vos te', 'hubieras ido?'),
    lado='izq', transicion='barrido', ambiente='hojas', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
