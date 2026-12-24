"""313 El bandoneón nació para la iglesia."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=313, nombre='El bandoneón nació para la iglesia', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 72),
           texto='¡El bandoneón, el alma del tango, nació para tocar música de iglesia! Lleva el nombre de Heinrich Band, un alemán de hace casi doscientos años. Servía para las iglesias que no podían pagar un órgano. Los inmigrantes lo trajeron a Buenos Aires, ¡y se volvió tanguero! ¿Lo juntarías con tu guitarra?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "BANDONEÓN", AC)
    k = 0.5 + 0.5 * math.sin(t * 2.1)
    ab = 44 + 62 * k
    cx, cy, H = 240, 238, 82
    c = 6 * math.sin(t * 2.1 + 0.6)
    n = 9
    for i in range(n):
        x0, x1 = cx - ab + 2 * ab * i / n, cx - ab + 2 * ab * (i + 1) / n
        xm = (x0 + x1) / 2
        q0, q1 = math.sin(math.pi * i / n), math.sin(math.pi * (i + 1) / n)
        up = lambda q: cy - H + 10 - (12 + c) * q
        dn = lambda q: cy + H - 10 - (12 + c) * q
        tp.poly([(x0, up(q0) + 9), (xm, up((q0 + q1) / 2) - 7), (x1, up(q1) + 9), (x1, dn(q1) - 9), (xm, dn((q0 + q1) / 2) + 7), (x0, dn(q0) - 9)], fill=(150, 46, 40) if i % 2 else (124, 34, 34), outline=TINTA, w=3)
        tp.line([(xm, up((q0 + q1) / 2) - 5), (xm, dn((q0 + q1) / 2) + 5)], 3, (240, 200, 120))
    for s in (-1, 1):
        x = cx + s * (ab + 38)
        tp.rect(x - 40, cy - H, x + 40, cy + H, fill=(54, 34, 26), outline=TINTA, w=5, r=8)
        tp.rect(x - 32, cy - H + 8, x + 32, cy + H - 8, outline=(214, 170, 90), w=3, r=6)
        for i in range(3):
            for j in range(5):
                on = (int(t * 5) + i * 2 + j + (3 if s > 0 else 0)) % 7 == 0
                tp.circle(x - 18 + i * 18, cy - 44 + j * 22, 7 if on else 6, fill=(255, 200, 90) if on else (246, 240, 224))
    P.notas(tp, t, 90, 390, 146, 100, 3, AC, 0.6)


SPEC = P.spec(
    313, "lacre", "milonga", ['EL BANDONEÓN', 'NACIÓ PARA', 'LA IGLESIA'], 'Lleva', 'iglesia', '¡DE IGLESIA!',
    fondos=[(None, 143), ('Servia', 108), ('Los inmigrantes', 100)],
    poses=[(None, 'señala'), ('iglesia', 'susto'), ('Lleva', 'explica'), ('Servia', 'explica'), ('tanguero', 'festeja'), ('Lo juntarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Lleva', 'Servia', 'HEINRICH BAND,', 'ALEMANIA'), ('Servia', 'Los inmigrantes', 'PARA IGLESIAS', 'SIN ÓRGANO'), ('Los inmigrantes', 'Lo juntarias', 'VINO EN BARCO', 'Y SE HIZO TANGUERO')],
    preg=('Lo juntarias', '¿Lo juntarías', 'con tu guitarra?'),
    lado='der', transicion='persiana', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
