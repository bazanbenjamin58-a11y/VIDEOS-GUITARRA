"""323 Una página que dura 18 horas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=323, nombre='Una página que dura 18 horas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 66),
           texto='¡Esta partitura es de una sola página, y dura más de dieciocho horas! Erik Satie anotó que había que repetirla ochocientas cuarenta veces. En Nueva York, en mil novecientos sesenta y tres, varios pianistas se turnaron toda la noche. ¡Y te devolvían plata si aguantabas! ¿Vos cuánto aguantarías?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "REPETIR 840 VECES", AC)
    tp.rect(126, 84, 354, 266, fill=(255, 250, 232), outline=TINTA, w=4, r=6)
    for s in range(3):
        for k in range(5):
            y = 104 + s * 54 + k * 7
            tp.line([(140, y), (340, y)], 2, (140, 110, 80))
        for i in range(8):
            tp.circle(160 + i * 23, 104 + s * 54 + (i * 5 + s * 3) % 7 * 4, 5, fill=TINTA)
    u = (t * 0.8) % 1
    s = int(t * 2.4) % 3
    x = 140 + 200 * ((t * 2.4) % 1)
    tp.line([(x, 98 + s * 54), (x, 138 + s * 54)], 5, AC)
    q0 = -t * 4
    pts = [(404 + 30 * math.cos(q0 + i * 0.27), 170 + 30 * math.sin(q0 + i * 0.27)) for i in range(18)]
    tp.line(pts, 9, AC)
    fx, fy = pts[-1]
    d = q0 + 17 * 0.27 + math.pi / 2
    f = P.giro(fx, fy, 1, math.degrees(d))
    tp.poly([f(18, 0), f(-6, -15), f(-6, 15)], fill=AC)
    k = P.lerp3((255, 208, 90), (110, 120, 170), 0.5 + 0.5 * math.sin(t * 1.2))
    tp.circle(76, 170, 32, fill=k, outline=TINTA, w=4)
    if math.sin(t * 1.2) > 0:
        tp.circle(90, 158, 26, fill=CARD)
    P.teclado(tp, 60, 284, 330, 352, 12, (int(t * 5) % 12, (int(t * 5) + 4) % 12), (255, 170, 80))
    n = 1 + int(t * 53) % 840
    tp.rect(342, 292, 446, 344, fill=TINTA, r=10)
    tp.text(394, 318, str(n), "arialblack", 36, (255, 214, 130))


SPEC = P.spec(
    323, "lacre", "vals", ['UNA SOLA PÁGINA', 'QUE DURA', '18 HORAS'], 'Erik', 'horas', '¡18 HORAS!',
    fondos=[(None, 90), ('En Nueva', 147), ('Y te', 91)],
    poses=[(None, 'señala'), ('horas', 'susto'), ('Erik', 'explica'), ('En Nueva', 'explica'), ('Y te', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Erik', 'En Nueva', 'ERIK SATIE:', 'REPETIR 840 VECES'), ('En Nueva', 'Y te', 'PIANISTAS', 'POR TURNOS'), ('Y te', 'Vos', '5 CENTAVOS', 'CADA 20 MINUTOS')],
    preg=('Vos', '¿Vos cuánto', 'aguantarías?'),
    lado='izq', transicion='circulo', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
