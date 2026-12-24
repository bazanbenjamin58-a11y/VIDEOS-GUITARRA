"""508 La C del pentagrama no es una letra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=508, nombre='La C del pentagrama no es una letra', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 70),
           texto='¡Esa C del pentagrama no es una letra! Muchos creen que es la C de compás. En realidad es un círculo roto. Hace siglos, el círculo entero marcaba el tres, que era el tiempo perfecto. Y el círculo cortado marcaba el dos: el imperfecto. ¡Hoy quedó para el cuatro cuartos! ¿Vos qué creías que era?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("ent", "cor", "hoy"), 1.5)
    P.tit(tp, w, ("¿UNA LETRA?", "ENTERO = 3", "ROTO = 2", "HOY = 4/4")[k], COLOR, m=44)
    y0, dy = 154, 30
    for i in range(5):
        tp.line([(42, y0 + i * dy), (438, y0 + i * dy)], 4, TIZA)
    tp.line([(42, y0), (42, y0 + 4 * dy)], 6, TIZA)
    tp.line([(438, y0), (438, y0 + 4 * dy)], 6, TIZA)
    # el círculo: entero o abierto
    cx, cy, r = 120, y0 + 2 * dy, 56
    if TT:
        ab = 1 - P.paso(t, TT, "ent", dur=0.5) + P.paso(t, TT, "cor", dur=0.25)
    else:
        ab = (1, 0, 1, 1)[k]
    ab = max(0, min(1, ab))
    a0 = 46 * ab
    pts = [(cx + r * math.cos(math.radians(q)), cy + r * math.sin(math.radians(q))) for q in [a0 + (360 - 2 * a0) * z_ / 48 for z_ in range(49)]]
    tp.line(pts, 21, (30, 58, 46))
    tp.line(pts, 13, COLOR)
    if ab > 0.9:
        for q in (pts[0], pts[-1]):
            tp.circle(q[0], q[1], 6.5, fill=COLOR)
        if k == 2 or (k == 0 and not TT):
            u = (t * 1.2) % 1
            for d, e in ((26, -16), (32, 4), (24, 20)):
                tp.poly([(cx + r + 6 + d * u, cy + e - 5), (cx + r + 16 + d * u, cy + e), (cx + r + 6 + d * u, cy + e + 6)], fill=COLOR)
    # tiempos que se encienden
    n = (0, 3, 2, 4)[k]
    if n:
        b = int(t * 2.2) % n
        an = 216 / n
        for i in range(n):
            x = 212 + an * (i + 0.5) - (0 if n != 4 else 0)
            e = 1 if i == b else 0
            f_ = 1 - (t * 2.2) % 1
            yy = y0 + 2 * dy + 16 - (14 * f_ if e else 0)
            tp.line([(x + 11, yy), (x + 11, yy - 66)], 6, COLOR if e else TIZA)
            tp.ellipse(x - 14, yy - 11, x + 13, yy + 11, fill=COLOR if e else TIZA)
            tp.text(x, y0 + 4 * dy + 36, str(i + 1), "arialblack", 34 if e else 27, COLOR if e else TIZA)
    else:
        tp.text(320, y0 + 2 * dy, "¿C?", "arialblack", 76 + 5 * math.sin(t * 5), COLOR)
    m_ = ("", "TIEMPO PERFECTO", "TIEMPO IMPERFECTO", "")[k]
    if m_:
        tp.text(240, 116, m_, "arialblack", 24, TIZA)
    elif k == 3:
        tp.text(240, 116, "4 NEGRAS POR COMPÁS", "arialblack", 23, TIZA)


SPEC = P.spec(
    508, "pizarra", "lofi", ['ESTA C NO ES', 'UNA LETRA:', 'ESTÁ ROTA'], 'circulo', 'letra', '¡CRAC!',
    fondos=[(None, 107), ('siglos', 157), ('Hoy', 87)],
    poses=[(None, 'señala'), ('letra', 'susto'), ('circulo', 'explica'), ('siglos', 'explica'), ('Hoy', 'festeja'), ('creias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('circulo', 'siglos', 'NO ES UNA C:', 'ES UN CÍRCULO ROTO'), ('siglos', 'Hoy', 'ENTERO: 3, PERFECTO', 'ROTO: 2, IMPERFECTO'), ('Hoy', 'creias', 'HOY QUIERE DECIR', 'CUATRO CUARTOS')],
    preg=('creias', '¿Vos qué', 'creías que era?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'ent': 'circulo entero', 'cor': 'circulo cortado', 'hoy': 'quedo para'})
