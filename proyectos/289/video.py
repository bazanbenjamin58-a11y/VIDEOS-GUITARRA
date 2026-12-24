"""289 La marca que lleva un apodo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=289, nombre='La marca que lleva un apodo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 62),
           texto='¡Esta marca de guitarras lleva el apodo de su dueño! Se llamaba Epaminondas Stathopoulos, hijo de un luthier griego, y todos le decían Epi. Le sumó phone, que en griego es sonido, ¡y quedó Epiphone! Años después la compró Gibson. ¿Vos qué nombre le pondrías a tu marca?')


def dibujo(tp, w, h, t, ki):
    u = P.paso(t, TT, "x")
    P.tit(tp, w, "¡EPIPHONE!" if u > 0.85 else "EPI + PHONE", AC)
    d = 34 * (1 - u)
    if u > 0.85:
        P.rayos(tp, 240, 160, 96, 132, 18, COLOR, t, 7)
    y = 160
    tp.poly([(64 - d, y - 48), (206 - d, y - 48), (206 - d, y - 16)] + [(206 - d + 18 * math.sin(q), y - 16 * math.cos(q)) for q in [i * math.pi / 8 for i in range(9)]] + [(206 - d, y + 48), (64 - d, y + 48)], fill=(226, 72, 60), outline=TINTA, w=5)
    tp.poly([(206 + d, y - 48), (420 + d, y - 48), (420 + d, y + 48), (206 + d, y + 48), (206 + d, y + 16)] + [(206 + d + 18 * math.sin(q), y - 16 * math.cos(q)) for q in [math.pi - i * math.pi / 8 for i in range(9)]] + [(206 + d, y - 16)], fill=(40, 110, 214), outline=TINTA, w=5)
    tp.text(134 - d, y, "EPI", "arialblack", 48, WHITE)
    tp.text(322 + d, y, "PHONE", "arialblack", 46, WHITE)
    P.monigote(tp, 110, 362, 0.92, (90, 70, 60), pelo=(60, 44, 34), brazos=(60, 150 + 14 * math.sin(t * 6)), boca=0.4 + 0.3 * math.sin(t * 9))
    guitar(tp, 312, 312, 0.3, 72, "acustica")
    if u > 0.85:
        P.notas(tp, t, 180, 420, 280, 226, 4, AC, 0.6)


SPEC = P.spec(
    289, "azul", "pop", ['ESTA MARCA LLEVA', 'EL APODO DE', 'SU DUEÑO'], 'llamaba', 'apodo', '¡UN APODO!',
    fondos=[(None, 88), ('llamaba', 129), ('Epiphone', 87)],
    poses=[(None, 'señala'), ('apodo', 'susto'), ('llamaba', 'explica'), ('Le sumo', 'explica'), ('Epiphone', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('llamaba', 'Le sumo', 'EPAMINONDAS:', 'PARA TODOS, EPI'), ('Le sumo', 'Anos', 'EPI + PHONE,', 'SONIDO EN GRIEGO'), ('Anos', 'Vos', 'EN 1957', 'LA COMPRÓ GIBSON')],
    preg=('Vos', '¿Qué nombre', 'le pondrías?'),
    lado='der', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'quedo Epiphone'})
