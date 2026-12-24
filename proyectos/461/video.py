"""461 La canción hecha para relajarte."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=461, nombre='La canción hecha para relajarte', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 66),
           texto='¡Hicieron una canción solo para que te relajes! Weightless, de Marconi Union, se armó con terapeutas del sonido. Arranca a sesenta pulsos por minuto, y baja despacito hasta cincuenta. En un estudio chico, la ansiedad bajó un sesenta y cinco por ciento. ¿Qué canción te calma a vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "RESPIRÁ HONDO…", AC, m=41)
    B = (14, 18, 34)
    c = min(1, max(0, (t - TT["a"]) / max(1, TT["b"] - TT["a"]))) if TT else (t % 8) / 8
    bpm = 60 - 10 * c
    tp.rect(34, 82, 446, 360, fill=(34, 44, 92))
    tp.circle(376, 134, 28, fill=(255, 244, 206))
    tp.circle(366, 126, 24, fill=(34, 44, 92))
    for i in range(18):
        x, y = 48 + (i * 137) % 384, 92 + (i * 59) % 130
        tp.circle(x, y, 1.6 + 1.3 * abs(math.sin(t * 1.4 + i)), fill=(220, 230, 255))
    fl = 8 * math.sin(t * 1.3)
    x, y = 190, 214 + fl
    for a, b_, r in ((-104, 22, 26), (-70, 8, 34), (-26, 16, 38), (22, 14, 38), (66, 8, 34), (102, 22, 26)):
        tp.circle(x + a, y + b_ + 14, r, fill=(150, 170, 226))
    for a, b_, r in ((-104, 22, 26), (-70, 8, 34), (-26, 16, 38), (22, 14, 38), (66, 8, 34), (102, 22, 26)):
        tp.circle(x + a, y + b_ + 8, r, fill=(226, 234, 255))
    tp.line([(x + 30, y - 22), (x + 84, y - 26)], 27, B)
    tp.line([(x + 30, y - 22), (x + 84, y - 26)], 19, (70, 80, 130))
    tp.line([(x - 40, y - 26), (x + 30, y - 22)], 40, B)
    re = 3 * math.sin(t * 1.6)
    tp.line([(x - 40, y - 26 - re * 0.4), (x + 30, y - 22 - re * 0.2)], 32, (70, 200, 190))
    tp.ellipse(x + 82, y - 48, x + 104, y - 18, fill=(250, 246, 236), outline=B, w=3)
    tp.circle(x - 72, y - 34, 24, fill=(240, 194, 156), outline=B, w=4)
    tp.poly(P.suave([(x - 97, y - 30), (x - 94, y - 54), (x - 70, y - 62), (x - 52, y - 50), (x - 70, y - 50), (x - 86, y - 36)]), fill=(70, 46, 36), outline=B, w=2)
    tp.arc(x - 66, y - 36, 5, 20, 160, 3, B)
    tp.arc(x - 60, y - 27, 5, 20, 150, 3, B)
    tp.arc(x - 72, y - 36, 27, 200, 330, 5, (255, 140, 90))
    tp.circle(x - 78, y - 28, 9, fill=(255, 140, 90), outline=B, w=3)
    for j in range(3):
        u = (t * 0.22 + j / 3) % 1
        tp.text(x - 44 + 40 * u, y - 70 - 46 * u, "z", "arialblack", 13 + 13 * u, P.lerp3((170, 220, 255), (34, 44, 92), max(0, u - 0.5) * 1.8))
    tp.rect(46, 292, 434, 350, fill=(14, 20, 44), outline=(70, 120, 180), w=3, r=10)
    ph = lambda s: s * (1.0 - 0.06 * s / 8)
    pts = []
    for i in range(62):
        s = (t % 8) - (61 - i) * 0.05
        q = ph(max(0, s)) % 1 if s > 0 else 0.5
        pts.append((56 + i * 4.3, 322 - 20 * math.exp(-((q - 0.3) / 0.05) ** 2) + 9 * math.exp(-((q - 0.42) / 0.05) ** 2)))
    tp.line(pts, 4, AC)
    b = ph(t % 8) % 1
    e = 1 + 0.2 * math.exp(-((b - 0.3) / 0.12) ** 2)
    P.corazon(tp, 352, 321, 13 * e, (255, 90, 120))
    tp.text(402, 315, "%d" % round(bpm), "arialblack", 27, WHITE)
    tp.text(402, 337, "PULSOS", "arialblack", 11.5, (160, 190, 230))


SPEC = P.spec(
    461, "cian", "lofi", ['ESTA CANCIÓN', 'FUE HECHA PARA', 'RELAJARTE'], 'Weightless', 'relajes', '¡RESPIRÁ!',
    fondos=[(None, 84), ('pulsos', 126), ('ansiedad', 163)],
    poses=[(None, 'señala'), ('relajes', 'festeja'), ('Weightless', 'explica'), ('pulsos', 'explica'), ('ansiedad', 'explica'), ('Que cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Weightless', 'pulsos', 'WEIGHTLESS, DE', 'MARCONI UNION'), ('pulsos', 'estudio', 'DE 60 A 50 PULSOS', 'POR MINUTO'), ('estudio', 'Que cancion', 'LA ANSIEDAD BAJÓ', 'UN 65 %')],
    preg=('Que cancion', '¿Qué canción', 'te calma?'),
    lado='der', transicion='fundido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'sesenta', 'b': 'cincuenta'})
