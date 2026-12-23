"""196 Cómo suena así de pesado."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=196, nombre='Cómo suena así de pesado', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 60),
           texto='¿Cómo hacen para que suene así de pesado? ¡Apoyando la mano! Se llama palm mute. Apoyá el costado de la palma bien pegado al puente, y tocá las cuerdas graves. Si no suena la nota, estás muy adelante. Si suena abierta, muy atrás. ¿Te sale parejo?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "PALM MUTE", AC)
    u = (t * 3.2) % 1
    g = math.exp(-u * 8)
    tp.rect(30, 85, 450, 330, fill=(214, 70, 60), r=12)
    tp.rect(380, 110, 420, 305, fill=(210, 212, 222), outline=TINTA, w=4, r=6)
    for i in range(6):
        y = 124 + i * 34
        P.vibra(tp, 30, 380, y, 6 * g if i > 2 else 0, t, 2 + i * 0.9, (250, 246, 235))
    d = 5 * g
    pal = (236, 188, 150)
    P.pua(tp, 212, 272 + 2 * d, 0.8, (255, 205, 60), TINTA, 20)
    dedos = [([(318, 262 + d), (292, 306 + d)], 24), ([(342, 270 + d), (324, 312 + d)], 24), ([(366, 270 + d), (356, 308 + d)], 22),
             ([(330, 178 + d), (264, 206 + d), (230, 252 + d)], 27), ([(330, 238 + d), (276, 256 + d), (236, 262 + d)], 25)]
    for g_, c_ in ((9, TINTA), (0, pal)):
        tp.poly([(470, 70 - g_ / 2), (470, 158 + g_ / 2), (414, 226 + d + g_ / 2), (346 - g_ / 2, 172 + d - g_ / 2)], fill=c_)
        for pts, q in dedos:
            tp.line(pts, q + g_, c_)
        tp.ellipse(296 - g_ / 2, 160 + d - g_ / 2, 412 + g_ / 2, 286 + d + g_ / 2, fill=c_)
    tp.line([(318, 196 + d), (268, 212 + d), (238, 246 + d)], 3, (196, 140, 106))
    tp.text(240, 354, "TUCU TUCU TUCU", "arialblack", 26, TINTA)


SPEC = P.spec(
    196, "rojo", "rock", ['¿CÓMO SUENA', 'ASÍ DE', 'PESADO?'], 'llama', 'mano', '¡LA MANO!',
    fondos=[(None, 96), ('llama', 103), ('abierta', 86)],
    poses=[(None, 'señala'), ('mano', 'festeja'), ('llama', 'explica'), ('puente', 'explica'), ('adelante', 'susto'), ('parejo', 'señala')],
    dibujo=dibujo,
    tarjetas=[('llama', 'graves', 'APOYÁ LA PALMA', 'PEGADA AL PUENTE'), ('graves', 'abierta', '¿NO SUENA LA NOTA?', 'MUY ADELANTE'), ('abierta', 'parejo', '¿SUENA ABIERTA?', 'MUY ATRÁS')],
    preg=('parejo', '¿Te sale', 'parejo?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
