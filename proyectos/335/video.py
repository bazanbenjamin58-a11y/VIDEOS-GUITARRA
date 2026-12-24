"""335 El banjo no nació en el campo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=335, nombre='El banjo no nació en el campo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 72),
           texto='¡El banjo no lo inventaron los vaqueros! Lo crearon africanos esclavizados en América, recordando los instrumentos de su tierra. Uno de sus parientes es el akonting: una calabaza con cuero, un palo y tres cuerdas. Con los siglos, llegó a todo el mundo. ¡Y su raíz es africana! ¿Lo sabías?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "PARIENTES", AC)

    def inst(x, y, viejo, ang):
        f = P.giro(x, y, 1, ang)
        tp.line([f(0, -30), f(0, -178)], 15 if viejo else 19, TINTA)
        tp.line([f(0, -30), f(0, -176)], 9 if viejo else 13, (150, 100, 56) if viejo else (96, 58, 36))
        if not viejo:
            tp.poly([f(-13, -176), f(13, -176), f(17, -206), f(-17, -206)], fill=(96, 58, 36), outline=TINTA, w=4)
            for s in (-1, 1):
                for k in (184, 198):
                    tp.circle(*f(s * 20, -k), 5, fill=(236, 226, 200), outline=TINTA, w=2)
        tp.circle(*f(0, 0), 62, fill=(206, 140, 66) if viejo else (190, 196, 208), outline=TINTA, w=5)
        if viejo:
            for i in range(14):
                q = i * math.pi / 7
                tp.line([f(48 * math.cos(q), 48 * math.sin(q)), f(56 * math.cos(q), 56 * math.sin(q))], 4, (110, 64, 26))
        else:
            for i in range(14):
                q = i * math.pi / 7
                tp.circle(*f(56 * math.cos(q), 56 * math.sin(q)), 4, fill=(120, 126, 140))
        tp.circle(*f(0, 0), 47, fill=(250, 240, 216), outline=TINTA, w=3)
        tp.poly([f(-20, 22), f(20, 22), f(20, 29), f(-20, 29)], fill=(110, 64, 26))
        m = 3 if viejo else 5
        for i in range(m):
            dx = (i - (m - 1) / 2) * (6 if viejo else 4.6)
            a = 2.4 * math.sin(t * 44 + i * 1.6)
            tp.line([f(dx * (1.4 - 0.05 * k) + a * math.sin(math.pi * k / 8), 25 - 24.5 * k) for k in range(9)], 2, TINTA)
    s = 4 * math.sin(t * 2.4)
    inst(120, 280, True, -8 + s)
    inst(348, 280, False, 8 - s)
    u = (t * 0.8) % 1
    for j in range(3):
        x = 206 + 22 * j
        on = int(t * 4) % 3 == j
        tp.poly([(x, 196), (x + 18, 210), (x, 224)], fill=AC if on else (214, 176, 130))


SPEC = P.spec(
    335, "lacre", "folk", ['EL BANJO NO LO', 'INVENTARON LOS', 'VAQUEROS'], 'Lo crearon', 'vaqueros', '¡NO, NO!',
    fondos=[(None, 130), ('Uno de sus', 160), ('Con los siglos', 110)],
    poses=[(None, 'señala'), ('vaqueros', 'susto'), ('Lo crearon', 'explica'), ('Uno de sus', 'explica'), ('Y su raiz', 'festeja'), ('Lo sabias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Lo crearon', 'Uno de sus', 'LO CREARON', 'AFRICANOS EN AMÉRICA'), ('Uno de sus', 'Con los siglos', 'EL AKONTING:', 'CALABAZA Y CUERO'), ('Con los siglos', 'Lo sabias', 'SU RAÍZ', 'ES AFRICANA')],
    preg=('Lo sabias', '¿Lo', 'sabías?'),
    lado='der', transicion='persiana', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
