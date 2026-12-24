"""379 El reggae toca donde los demás callan."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=379, nombre='El reggae toca donde los demás callan', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 62),
           texto='¿Por qué el reggae da ganas de moverse? ¡Porque la guitarra toca justo donde los demás callan! Contá uno, dos, tres, cuatro, y rasgueá en el dos y en el cuatro, cortito, soltando la mano enseguida. Y el bombo cae en el tres. ¡Ya estás en la playa! ¿Te sale sin acelerarte?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "UNO ¡CHAC! TRES ¡CHAC!", AC)
    v = t * 2.4
    n = int(v) % 4
    f = v % 1
    for i in range(4):
        x = 42 + i * 101
        on = i == n
        c = (60, 180, 90) if i % 2 else ((250, 206, 60) if i == 0 else (226, 60, 60))
        e = 8 * (1 - f) if on else 0
        tp.rect(x - e, 96 - e, x + 92 + e, 188 + e, fill=c if on else P.lerp3(c, (20, 30, 24), 0.62), outline=WHITE if on else P.lerp3(c, (20, 30, 24), 0.3), w=5 if on else 3, r=14)
        tp.text(x + 46, 128, str(i + 1), "arialblack", 40, WHITE)
        tp.text(x + 46, 166, ("...", "CHAC", "BOMBO", "CHAC")[i], "arialblack", 19, WHITE)
    toca = n % 2 == 1
    for s in range(6):
        y = 222 + s * 16
        a = 6 * max(0, 1 - f * 3) if toca else 0
        tp.line([(44 + k * 11.6, y + a * math.sin(math.pi * k / 20) * math.sin(t * 70 + k)) for k in range(21)], 2 + s * 0.6, (250, 240, 200) if toca and f < 0.4 else (110, 130, 116))
    P.pua(tp, 160, 262 + (40 * f if toca and f < 0.5 else 0) - 20, 1.0, AC, WHITE, 0)
    g = max(0, 1 - f * 3) if n == 2 else 0
    tp.circle(372, 268, 60 + 5 * g, fill=(226, 60, 60), outline=WHITE, w=6)
    tp.circle(372, 268, 45 + 4 * g, fill=(250, 244, 226), outline=(20, 30, 24), w=3)
    tp.circle(372, 268, 15 + 5 * g, fill=(60, 180, 90))
    if g > 0:
        for s in (-1, 1):
            tp.line([(372 + s * 78, 240), (372 + s * 78, 296)], 6, P.lerp3(CARD, (255, 220, 120), g)) if 372 + s * 78 < 452 else None
    tp.text(160, 338, "CORTITO", "arialblack", 27, AC)


SPEC = P.spec(
    379, "lima", "reggae", ['EL REGGAE TOCA', 'DONDE LOS DEMÁS', 'CALLAN'], 'Conta', 'callan', '¡AL REVÉS!',
    fondos=[(None, 92), ('Conta', 91), ('Ya estas', 123)],
    poses=[(None, 'señala'), ('callan', 'susto'), ('Conta', 'explica'), ('Y el bombo', 'explica'), ('Ya estas', 'festeja'), ('Te sale', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Conta', 'Y el bombo', 'RASGUEÁ EN EL 2', 'Y EN EL 4'), ('Y el bombo', 'Ya estas', 'EL BOMBO CAE', 'EN EL 3'), ('Ya estas', 'Te sale', 'CORTITO Y', 'SIN APURO')],
    preg=('Te sale', '¿Te sale sin', 'acelerarte?'),
    lado='der', transicion='circulo', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
