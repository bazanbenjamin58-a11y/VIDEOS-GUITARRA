"""327 Por qué odiás tu voz grabada."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=327, nombre='Por qué odiás tu voz grabada', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 70),
           texto='¿Por qué tu voz grabada te suena horrible? Porque cuando hablás, también te escuchás por los huesos de la cabeza, y eso le suma graves. El celular graba solo lo que viaja por el aire. O sea: así te escuchan los demás. ¡Y ya están acostumbrados! ¿Te bancás tu voz grabada?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "HUESO + AIRE", AC)
    cx, cy = 136, 186
    for k in range(3):
        u = (t * 1.3 + k / 3) % 1
        tp.circle(cx, cy, 70 + 26 * u, outline=P.lerp3((255, 140, 50), CARD, u), w=8)
    tp.circle(cx, cy, 68, fill=(236, 188, 150), outline=TINTA, w=5)
    tp.poly([(cx + 69 * math.cos(q), cy + 69 * math.sin(q)) for q in [math.pi * 1.04 + i * math.pi * 0.92 / 16 for i in range(17)]] + [(cx + 30, cy - 30), (cx - 24, cy - 36)], fill=(52, 34, 26))
    for s in (-1, 1):
        tp.circle(cx + s * 24, cy - 6, 6, fill=TINTA)
        tp.ellipse(cx + s * 70 - 10, cy - 12, cx + s * 70 + 10, cy + 18, fill=(224, 170, 130), outline=TINTA, w=4)
    m = 5 + 11 * abs(math.sin(t * 8))
    tp.ellipse(cx - 16, cy + 32 - m, cx + 16, cy + 32 + m, fill=(120, 30, 40), outline=TINTA, w=3)
    tp.rect(296, 98, 402, 278, fill=(30, 32, 44), outline=TINTA, w=5, r=16)
    tp.rect(306, 116, 392, 254, fill=(255, 236, 208), r=5)
    tp.circle(349, 266, 6, fill=(120, 126, 146))
    P.onda(tp, 312, 386, 184, 17, t, (226, 60, 60), 5, 0.17)
    tp.circle(324, 134, 7, fill=(226, 60, 60) if math.sin(t * 7) > -0.2 else (246, 190, 170))
    for x0, hs, n in ((76, (1.0, 0.72, 0.5), "VOS"), (290, (0.26, 0.64, 0.5), "CELU")):
        for i, k in enumerate(hs):
            a = 66 * k * (0.86 + 0.14 * math.sin(t * 9 + i * 1.7 + x0))
            tp.rect(x0 + i * 26, 352 - a, x0 + 20 + i * 26, 352, fill=((255, 120, 40), (255, 176, 66), (255, 214, 130))[i], outline=TINTA, w=3, r=3)
        tp.text(x0 + 112, 336, n, "arialblack", 26, TINTA)


SPEC = P.spec(
    327, "naranja", "lofi", ['¿POR QUÉ ODIÁS', 'TU VOZ', 'GRABADA?'], 'Porque', 'horrible', '¿ESE SOY YO?',
    fondos=[(None, 99), ('El celular', 87), ('O sea', 120)],
    poses=[(None, 'señala'), ('horrible', 'susto'), ('Porque', 'explica'), ('El celular', 'explica'), ('O sea', 'festeja'), ('Te bancas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Porque', 'El celular', 'TE ESCUCHÁS POR', 'LOS HUESOS'), ('El celular', 'O sea', 'EL CELULAR GRABA', 'SOLO EL AIRE'), ('O sea', 'Te bancas', 'ASÍ TE ESCUCHAN', 'LOS DEMÁS')],
    preg=('Te bancas', '¿Te bancás tu', 'voz grabada?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
