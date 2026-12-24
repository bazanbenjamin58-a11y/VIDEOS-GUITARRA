"""483 Una cuerda para encontrar todos los acordes."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=483, nombre='Una cuerda para encontrar todos los acordes', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 66),
           texto='¡Con una sola cuerda encontrás cualquier acorde mayor! En la sexta: traste uno, Fa. Tres, Sol. Cinco, La. Siete, Si. Ocho, Do. Diez, Re. Poné ahí la cejilla con la forma de Mi mayor, ¡y listo: ese es tu acorde! La misma mano, siete acordes. ¿Cuál te sale mejor?')


def dibujo(tp, w, h, t, ki):
    B = (24, 44, 34)
    L = ((1, "Fa"), (3, "Sol"), (5, "La"), (7, "Si"), (8, "Do"), (10, "Re"))
    k, f = int(t / 1.25) % 6, (t / 1.25) % 1
    if TT:
        ks = [TT[c] - 0.05 for c in "abcdef"]
        k, f = int(t / 0.9) % 6, (t / 0.9) % 1
        if ks[0] < t < TT["z"]:
            k = sum(t > q for q in ks) - 1
            f = min(1, (t - ks[k]) / 0.8)
    P.tit(tp, w, "TRASTE %d = %s" % (L[k][0], L[k][1].upper()), AC, m=42)
    x0, x1, y0, y1 = 34, 446, 118, 268
    fx = lambda n: x0 + (x1 - x0) * n / 11
    tp.rect(x0, y0 - 16, x1, y1 + 16, fill=(112, 70, 44), outline=B, w=5, r=5)
    for n in range(12):
        tp.line([(fx(n), y0 - 14), (fx(n), y1 + 14)], 9 if n == 0 else 4, (222, 226, 232))
    for n in (3, 5, 7, 9):
        tp.circle(fx(n - 0.5), (y0 + y1) / 2 + 14, 6, fill=(238, 232, 214))
    yy = lambda s: y0 + (s - 1) * (y1 - y0) / 5
    for s in range(1, 7):
        tp.line([(x0, yy(s)), (x1, yy(s))], 1.8 + s * 0.6, (240, 216, 160) if s == 6 else (206, 206, 206))
    p0 = L[k - 1][0] if k else L[-1][0]
    e = smooth(min(1, f / 0.3))
    n = p0 + (L[k][0] - p0) * e
    cx = fx(n - 0.5)
    tp.line([(cx, yy(1)), (cx, yy(6))], 25, B)
    tp.line([(cx, yy(1)), (cx, yy(6))], 18, (255, 206, 90))
    for s, d in ((3, 1), (5, 2), (4, 2)):
        q = min(fx(10.9) - 4, fx(n - 0.5 + d))
        tp.circle(q, yy(s), 12, fill=(90, 190, 240), outline=B, w=3)
    tp.circle(cx, yy(6), 18, fill=(230, 60, 60), outline=WHITE, w=4)
    tp.text(cx, yy(6) - 1, str(L[k][0]), "arialblack", 20 if L[k][0] < 10 else 17, WHITE)
    for i, (tr, no) in enumerate(L):
        on = i == k
        x = fx(tr - 0.5)
        yb = 314 if i % 2 == 0 or True else 314
        r = 21 if on else 17
        tp.rect(x - r, yb - r + 2, x + r, yb + r - 2, fill=(230, 60, 60) if on else (226, 240, 228), outline=B, w=3, r=7)
        tp.text(x, yb, no, "arialblack", 17 if on else 14, WHITE if on else B)
    tp.text(240, 350, "SEXTA CUERDA (LA MÁS GRUESA)", "arialblack", 15, B)


SPEC = P.spec(
    483, "verde", "rock", ['APRENDETE ESTA', 'CUERDA Y TENÉS', 'TODO EL MÁSTIL'], 'sexta', 'sola', '¡UNA SOLA!',
    fondos=[(None, 99), ('Pone ahi', 114), ('misma mano', 109)],
    poses=[(None, 'señala'), ('sola', 'susto'), ('sexta', 'explica'), ('Pone ahi', 'explica'), ('misma mano', 'festeja'), ('Cual te', 'señala')],
    dibujo=dibujo,
    tarjetas=[('sexta', 'Pone ahi', 'LA SEXTA CUERDA', 'TE DA EL NOMBRE'), ('Pone ahi', 'misma mano', 'CEJILLA + FORMA', 'DE MI MAYOR'), ('misma mano', 'Cual te', 'LA MISMA MANO,', 'SIETE ACORDES')],
    preg=('Cual te', '¿Cuál te sale', 'mejor?'),
    lado='der', transicion='barrido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'uno', 'b': 'Tres', 'c': 'Cinco', 'd': 'Siete', 'e': 'Ocho', 'f': 'Diez', 'z': 'Pone ahi'})
