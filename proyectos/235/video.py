"""235 El número uno que sale de la Biblia."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=235, nombre='El número uno que sale de la Biblia', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 60),
           texto='¡Este número uno lo escribieron hace más de dos mil años! La letra de Turn, Turn, Turn, de los Byrds, sale casi toda de Eclesiastés: tiempo de llorar, tiempo de reír, tiempo de paz. Pete Seeger le puso la música, y en mil novecientos sesenta y cinco llegó al uno. ¿La escuchaste?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "ECLESIASTÉS 3", AC)
    i = int(t * 0.75) % 4
    u = (t * 0.75) % 1
    par = (("LLORAR", "REÍR"), ("CALLAR", "HABLAR"), ("PLANTAR", "COSECHAR"), ("GUERRA", "PAZ"))[i]
    tp.text(240, 92, "TIEMPO DE", "arialblack", 27, TINTA)
    k = smooth(min(1, u * 4))
    for d, s, c in ((-1, par[0], (92, 112, 150)), (1, par[1], (196, 128, 30))):
        x = 240 + d * 118
        tp.rect(x - 100 * k, 116, x + 100 * k, 164, fill=c, outline=TINTA, w=4, r=10)
        if k > 0.7:
            tp.text(x, 140, s, "arialblack", min(30, 176 / (0.7 * len(s))), WHITE)
    tp.poly([(188, 186), (292, 186), (246, 262), (292, 338), (188, 338), (234, 262)], fill=(255, 250, 232), outline=TINTA, w=5)
    v_ = (t * 0.19) % 1
    a = 34 * (1 - v_)
    tp.poly([(240 - a, 252 - 60 * (1 - v_)), (240 + a, 252 - 60 * (1 - v_)), (240, 256)], fill=(224, 170, 70))
    b = 40 * math.sqrt(v_)
    tp.poly([(240 - b, 334), (240 + b, 334), (240, 334 - 54 * v_)], fill=(224, 170, 70))
    tp.line([(240, 256), (240, 332)], 3, (224, 170, 70))
    for y in (182, 342):
        tp.rect(172, y - 9, 308, y + 9, fill=(140, 84, 44), outline=TINTA, w=4, r=6)
    P.disco(tp, 390, 262, 58, (196, 60, 40), t, 0.55)
    P.notas(tp, t, 60, 130, 336, 190, 3, AC, 0.9)


SPEC = P.spec(
    235, "lacre", "folk", ['ESTE NÚMERO UNO', 'TIENE MÁS DE', '2000 AÑOS'], 'Turn', 'dos mil', '¡DE LA BIBLIA!',
    fondos=[(None, 117), ('Eclesiastes', 153), ('Pete', 93)],
    poses=[(None, 'señala'), ('dos mil', 'susto'), ('Turn', 'explica'), ('Eclesiastes', 'explica'), ('llego', 'festeja'), ('escuchaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Turn', 'Pete', 'ECLESIASTÉS 3:', 'TODO TIENE SU TIEMPO'), ('Pete', 'llego', 'PETE SEEGER', 'LE PUSO MÚSICA'), ('llego', 'escuchaste', 'THE BYRDS, 1965:', 'NÚMERO UNO')],
    preg=('escuchaste', '¿La', 'escuchaste?'),
    lado='der', transicion='circulo', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
