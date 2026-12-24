"""409 El micrófono torcido a propósito."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=409, nombre='El micrófono torcido a propósito', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 66),
           texto='¿Viste que el micrófono del puente está torcido? ¡No es un error! Del lado de las cuerdas gordas queda más lejos del puente, y suenan con más cuerpo. Del lado de las finitas queda más cerca, y suenan más brillantes. ¡Un solo micrófono, dos sonidos! ¿El tuyo está torcido?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡NO ES UN ERROR!", AC)
    B = (24, 30, 46)
    u = P.ida_vuelta(t, 1.0, 0.45)
    tp.rect(108, 82, 372, 360, fill=(96, 190, 226), outline=B, w=5, r=22)
    tp.rect(122, 96, 358, 268, fill=(248, 246, 238), outline=(190, 194, 204), w=3, r=20)
    x0, x1 = 158, 322
    f = P.giro(240, 214, 1, -15 * u)
    tp.poly([f(-104, -17), f(104, -17), f(104, 17), f(-104, 17)], fill=WHITE, outline=B, w=5)
    for j in range(6):
        a = -82 + j * 32.8
        tp.circle(*f(a, 0), 8, fill=(190, 196, 208), outline=B, w=2)
    tp.rect(140, 316, 340, 344, fill=(206, 212, 222), outline=B, w=4, r=5)
    for j in range(6):
        x = x0 + j * 32.8
        tp.rect(x - 11, 306, x + 11, 324, fill=(230, 234, 240), outline=B, w=3, r=3)
        g = 6.4 - j * 0.85
        a = (3.4 - j * 0.35) * (1 if (int(t * 2) % 2 == 0) == (j < 3) else 0.3)
        tp.line([(x + a * math.sin(math.pi * k / 20) * math.sin(k * 0.9 + t * 46), 84 + 224 * k / 20) for k in range(21)], g, (150, 156, 170))
    for s, xe, c in ((-1, 74, (206, 70, 50)), (1, 406, (24, 140, 80))):
        y = f(s * 104, 0)[1]
        tp.line([(xe, y + 6), (xe, 312)], 5, c)
        for yy, d in ((y + 2, 1), (316, -1)):
            tp.poly([(xe - 10, yy + d * 12), (xe + 10, yy + d * 12), (xe, yy)], fill=c)
        P.onda(tp, xe - 32, xe + 32, 126, 20 if s < 0 else 11, t, c, 5, 0.09 if s < 0 else 0.3)
        tp.text(xe, 172, "LEJOS" if s < 0 else "CERCA", "arialblack", 16, c) if u > 0.6 else tp.text(xe, 172, "IGUAL", "arialblack", 17, (140, 148, 164))


SPEC = P.spec(
    409, "azul", "pop", ['TU MICRÓFONO', 'ESTÁ TORCIDO…', '¡A PROPÓSITO!'], 'Del lado', 'torcido', '¡TORCIDO!',
    fondos=[(None, 88), ('finitas', 87), ('solo', 91)],
    poses=[(None, 'señala'), ('torcido', 'susto'), ('Del lado', 'explica'), ('finitas', 'explica'), ('solo', 'festeja'), ('tuyo', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Del lado', 'finitas', 'CUERDAS GORDAS:', 'MÁS CUERPO'), ('finitas', 'solo', 'CUERDAS FINITAS:', 'MÁS BRILLO'), ('solo', 'tuyo', 'UN MICRÓFONO,', 'DOS SONIDOS')],
    preg=('tuyo', '¿El tuyo', 'está torcido?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
