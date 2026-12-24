"""293 Dejó la púa por los vecinos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=293, nombre='Dejó la púa por los vecinos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 62),
           texto='¡Dejó la púa para no molestar a los vecinos! Wes Montgomery, genio del jazz, trabajaba de día y practicaba de noche. Con la púa sonaba muy fuerte, así que empezó a tocar con el pulgar. Le quedó un sonido redondo y suave, ¡que todos quisieron copiar! ¿Probaste alguna vez?')


def dibujo(tp, w, h, t, ki):
    pua = P.paso(t, TT, "x") < 0.5
    P.tit(tp, w, "CON PÚA" if pua else "CON PULGAR", (255, 110, 110) if pua else AC)
    tp.rect(44, 88, 300, 356, fill=(58, 50, 78), outline=WHITE, w=4)
    for i in range(3):
        for j in range(3):
            x, y = 64 + j * 78, 104 + i * 82
            centro = i == 1 and j == 1
            luz = centro or pua
            tp.rect(x, y, x + 60, y + 62, fill=(255, 214, 110) if luz else (30, 34, 56), outline=(20, 20, 30), w=4)
            if centro:
                P.pua(tp, x + 30, y + 32, 0.75, AC if not pua else (240, 60, 70), WHITE, 10 * math.sin(t * 12))
            elif pua:
                P.carita(tp, x + 30, y + 35 + 2 * math.sin(t * 14 + i + j), 21, (240, 130, 100), -1)
            else:
                k = (t * 0.6 + (i * 3 + j) * 0.17) % 1
                tp.text(x + 24 + 14 * k, y + 42 - 22 * k, "z", "arialblack", 18 + 10 * k, (150, 170, 220))
    cx, cy = 388, 232
    if pua:
        for j in range(10):
            q = j * math.pi / 5 + t * 2
            tp.line([(cx + 36 * math.cos(q), cy + 36 * math.sin(q)), (cx + (62 + 8 * math.sin(t * 30 + j)) * math.cos(q), cy + 62 * math.sin(q))], 7, (255, 110, 110))
        P.pua(tp, cx, cy, 0.95, (255, 110, 110), WHITE)
    else:
        for k in range(3):
            u = (t * 0.5 + k / 3) % 1
            tp.circle(cx, cy, 30 + 44 * u, outline=P.lerp3(AC, CARD, u), w=5)
        tp.poly([(cx - 19, cy + 74), (cx - 21, cy + 2), (cx - 15, cy - 22), (cx, cy - 31), (cx + 15, cy - 22), (cx + 21, cy + 2), (cx + 19, cy + 74)], fill=(150, 98, 66), outline=WHITE, w=4)
        tp.poly([(cx - 11, cy - 2), (cx - 9, cy - 19), (cx, cy - 24), (cx + 9, cy - 19), (cx + 11, cy - 2)], fill=(214, 170, 140))


SPEC = P.spec(
    293, "cian", "lofi", ['DEJÓ LA PÚA PARA', 'NO MOLESTAR A', 'LOS VECINOS'], 'Wes', 'vecinos', '¡SHHH!',
    fondos=[(None, 115), ('Con la', 99), ('redondo', 91)],
    poses=[(None, 'señala'), ('vecinos', 'susto'), ('Wes', 'explica'), ('Con la', 'explica'), ('redondo', 'festeja'), ('Probaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Wes', 'Con la', 'DE DÍA, LA FÁBRICA;', 'DE NOCHE, GUITARRA'), ('Con la', 'redondo', 'CAMBIÓ LA PÚA', 'POR EL PULGAR'), ('redondo', 'Probaste', 'UN SONIDO REDONDO', 'Y SUAVE')],
    preg=('Probaste', '¿Probaste', 'alguna vez?'),
    lado='der', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'con el pulgar'})
