"""243 El guitarrista del nombre al revés."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=243, nombre='El guitarrista del nombre al revés', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 60),
           texto='¡Tocaba Bach vestido de cacique y con plumas! Agustín Barrios, paraguayo, salía al escenario con el nombre de Nitsuga. Dalo vuelta: ¡es Agustín al revés! Con ese personaje recorrió media América, y hoy es uno de los grandes de la guitarra clásica. ¿Cómo queda tu nombre al revés?')


def dibujo(tp, w, h, t, ki):
    k = P.paso(t, TT, "x")
    P.tit(tp, w, "AL REVÉS" if k < 0.5 else "¡AGUSTÍN!", AC)
    cols = ((226, 60, 50), (250, 180, 40), (40, 150, 200), (60, 170, 90), (240, 120, 40), (150, 80, 190), (226, 60, 50), (250, 180, 40), (40, 150, 200))
    for i, c in enumerate(cols):
        a = -64 + i * 16 + 2 * math.sin(t * 2 + i)
        f = P.giro(240, 206, 1, a)
        tp.poly([f(0, -40), f(-12, -78), f(-9, -110), f(0, -124), f(9, -110), f(12, -78)], fill=c, outline=TINTA, w=3)
        tp.line([f(0, -42), f(0, -112)], 3, WHITE)
    tp.poly([(178, 190), (240, 170), (302, 190), (306, 210), (240, 192), (174, 210)], fill=(170, 106, 54), outline=TINTA, w=4)
    for i, ch in enumerate("NITSUGA"):
        j = 6 - i
        a = math.pi * k
        cx = 240
        d = (i - 3) * 60
        x = cx + d * math.cos(a)
        y = 276 + d * 0.42 * math.sin(a)
        tp.rect(x - 26, y - 31, x + 26, y + 31, fill=(250, 246, 230), outline=TINTA, w=4, r=8)
        tp.text(x, y, ch, "arialblack", 38, AC if (k < 0.02 or k > 0.98) else TINTA)


SPEC = P.spec(
    243, "verde", "milonga", ['TOCABA BACH', 'CON PLUMAS', 'DE CACIQUE'], 'Agustin', 'plumas', '¡CON PLUMAS!',
    fondos=[(None, 91), ('Dalo', 133), ('recorrio', 79)],
    poses=[(None, 'señala'), ('plumas', 'susto'), ('Agustin', 'explica'), ('Dalo', 'festeja'), ('recorrio', 'explica'), ('Como queda', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Agustin', 'Dalo', 'AGUSTÍN BARRIOS', 'MANGORÉ'), ('Dalo', 'recorrio', 'NITSUGA:', 'AGUSTÍN AL REVÉS'), ('recorrio', 'Como queda', 'UN GRANDE DE LA', 'GUITARRA CLÁSICA')],
    preg=('Como queda', '¿Cómo queda tu', 'nombre al revés?'),
    lado='der', transicion='persiana', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Dalo vuelta'})
