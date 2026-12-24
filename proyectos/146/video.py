"""146 Le dijeron que no tocaba más."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=146, nombre='Le dijeron que no tocaba más', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 62),
           texto='Le dijeron que no iba a tocar nunca más… ¡y ayudó a crear el heavy metal! Tony Iommi perdió la punta de dos dedos en una fábrica. Derritió una botella de plástico, se hizo unos dedales y volvió a tocar. Después fundó Black Sabbath. ¿Vos hubieras seguido?')


def dibujo(tp, w, h, t, ki):
    tp.text(w / 2, 46, "DEDALES CASEROS", "arialblack", 40, AC)
    piel = (212, 158, 118)
    tp.rect(48, 150, 112, 320, fill=(120, 215, 120), outline=WHITE, w=4, r=18)
    tp.rect(66, 118, 94, 152, fill=(225, 60, 70), outline=WHITE, w=4, r=6)
    tp.rect(54, 205, 106, 265, fill=WHITE, r=6)
    k = 6 * math.sin(t * 4)
    tp.line([(135 + k, 235), (188 + k, 235)], 12, AC)
    tp.poly([(182 + k, 212), (182 + k, 258), (216 + k, 235)], fill=AC)
    tp.rect(238, 262, 448, 345, fill=piel, r=30)
    for i, (x, y) in enumerate(((264, 160), (316, 130), (368, 142), (420, 178))):
        tp.rect(x - 22, y, x + 22, 300, fill=piel, r=22)
        if i in (1, 2):
            z = 3 * math.sin(t * 6 + i)
            tp.rect(x - 26, y - 14 + z, x + 26, y + 52 + z, fill=(120, 215, 120), outline=WHITE, w=4, r=22)


SPEC = P.spec(
    146, "cian", "rock", ['LE DIJERON QUE', 'NUNCA MÁS', 'IBA A TOCAR'], 'Tony', 'ayudo', '¡Y SIGUIÓ!',
    fondos=[(None, 158), ('Derritio', 96), ('Despues', 103)],
    poses=[(None, 'señala'), ('ayudo', 'festeja'), ('Tony', 'explica'), ('Derritio', 'explica'), ('Despues', 'festeja'), ('hubieras', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Tony', 'Derritio', 'PERDIÓ LA PUNTA', 'DE DOS DEDOS'), ('Derritio', 'Despues', 'SE HIZO DEDALES', 'CON UNA BOTELLA'), ('Despues', 'hubieras', 'Y FUNDÓ', 'BLACK SABBATH')],
    preg=('hubieras', '¿Vos hubieras', 'seguido?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
