"""403 La guitarra que no tenía curvas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=403, nombre='La guitarra que no tenía curvas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 66),
           texto='¿Quién dijo que una guitarra tiene que tener curvas? ¡Bo Diddley la hizo cuadrada! De chico, en la escuela, armó una con forma de caja, como las que se hacían con cajas de cigarros. En mil novecientos cincuenta y ocho, Gretsch se la fabricó. ¿Vos tocarías con una así?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¿CURVAS? NO, GRACIAS", AC, m=36)
    u = P.paso(t, TT, "x", dur=0.6)
    B = (40, 22, 14)
    C = [(-96, 0), (-84, -56), (-38, -72), (6, -48), (42, -58), (76, -34), (84, 0), (76, 34), (42, 58), (6, 48), (-38, 72), (-84, 56)]
    R = [(-104, 0), (-104, -62), (-42, -62), (6, -62), (44, -62), (92, -62), (92, 0), (92, 62), (44, 62), (6, 62), (-42, 62), (-104, 62)]
    S = P.suave(C, 6)
    L = [tuple(R[i][j] + (R[(i + 1) % 12][j] - R[i][j]) * k / 6 for j in (0, 1)) for i in range(12) for k in range(6)]
    f = P.giro(146, 212 + 4 * math.sin(t * 3), 1, -7)
    P.rayos(tp, 146, 212, 112, 128, 16, (255, 220, 150), t, 7)
    tp.poly([f(80, -11), f(256, -9), f(256, 9), f(80, 11)], fill=(96, 56, 34), outline=B, w=4)
    tp.poly([f(254, -13), f(306, -18), f(306, 18), f(254, 13)], fill=(214, 50, 44), outline=B, w=4)
    for i in range(7):
        tp.line([f(108 + i * 22, -9), f(108 + i * 22, 9)], 3, (230, 220, 200))
    tp.poly([f(a + (c - a) * u, b + (d - b) * u) for (a, b), (c, d) in zip(S, L)], fill=(214, 50, 44), outline=B, w=6)
    for x in (-22, 30):
        tp.poly([f(x - 9, -26), f(x + 9, -26), f(x + 9, 26), f(x - 9, 26)], fill=(236, 236, 240), outline=B, w=3)
    tp.poly([f(-66, -24), f(-52, -24), f(-52, 24), f(-66, 24)], fill=(200, 160, 80), outline=B, w=3)
    for j in range(4):
        y = -7.5 + j * 5
        tp.line([f(-58, y), f(300, y * 0.8)], 2, (250, 244, 230))
    for j, (a, b) in enumerate(((262, -24), (280, -26), (298, -28), (262, 24), (280, 26), (298, 28))):
        tp.circle(*f(a, b), 5, fill=(220, 220, 226), outline=B, w=2)
    s = P.giro(364, 306, 1, 5)
    tp.poly([s(-70, -40), s(70, -40), s(70, 40), s(-70, 40)], fill=(206, 156, 92), outline=B, w=5)
    tp.poly([s(-70, -40), s(70, -40), s(70, -24), s(-70, -24)], fill=(178, 124, 66), outline=B, w=4)
    tp.text(364, 312, "CIGARROS", "arialblack", 21, (150, 44, 30))
    tp.line([s(-54, 28), s(54, 28)], 4, (150, 44, 30))


SPEC = P.spec(
    403, "naranja", "blues", ['¿QUIÉN DIJO QUE', 'TENÍA QUE TENER', 'CURVAS?'], 'chico', 'cuadrada', '¡CUADRADA!',
    fondos=[(None, 80), ('cajas', 161), ('Gretsch', 88)],
    poses=[(None, 'señala'), ('cuadrada', 'susto'), ('chico', 'explica'), ('cajas', 'explica'), ('Gretsch', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('chico', 'cajas', 'LA ARMÓ DE CHICO', 'EN LA ESCUELA'), ('cajas', 'Gretsch', 'COMO LAS GUITARRAS', 'DE CAJA DE CIGARROS'), ('Gretsch', 'Vos', 'EN 1958 SE LA', 'FABRICÓ GRETSCH')],
    preg=('Vos', '¿Tocarías', 'con una así?'),
    lado='der', transicion='fundido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'cuadrada'})
