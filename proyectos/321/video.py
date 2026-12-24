"""321 El genio que nadie reconoció."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=321, nombre='El genio que nadie reconoció', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 62),
           texto='¡Uno de los mejores violinistas del mundo tocó en el subte, y casi nadie paró! Era Joshua Bell, con gorra, y con un violín de tres millones y medio de dólares. En cuarenta y cinco minutos pasaron más de mil personas. Juntó treinta y dos dólares. ¿Vos te hubieras frenado?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "Y NADIE PARABA", AC)
    tp.rect(24, 330, 456, 356, fill=(52, 58, 74))
    for i in range(7):
        tp.line([(30 + i * 62, 330), (22 + i * 62 + 8, 356)], 3, (80, 88, 108))
    for j in range(4):
        d = 1 if j % 2 else -1
        x = ((j * 131 + t * d * (92 + 26 * j)) % 500) - 10
        if 44 < x < 436:
            p = 26 * math.sin(t * 9 + j * 2)
            P.monigote(tp, x, 340, 1.0, (74, 82, 104), pelo=(56, 62, 80), piel=(110, 118, 142), brazos=(p, -p), borde=(34, 38, 52), espalda=True)
    x = 236
    ar = 24 * math.sin(t * 5.5)
    P.monigote(tp, x, 350, 1.5, (40, 90, 200), pelo=(60, 40, 30), brazos=(96, 88), borde=(12, 14, 20))
    tp.poly([(x - 32, 168), (x - 28, 148), (x, 140), (x + 28, 148), (x + 32, 168)], fill=(226, 60, 60), outline=(12, 14, 20), w=4)
    tp.line([(x - 8, 169), (x + 44, 171)], 9, (180, 40, 44))
    f = P.giro(x + 48, 204, 0.8, 74)
    tp.line([f(0, -20), f(0, -84)], 7, (70, 40, 24))
    for r2, c in ((3, (12, 14, 20)), (0, (206, 100, 40))):
        for y, r in ((-8, 19), (24, 25)):
            tp.circle(*f(0, y), r * 0.8 + r2, fill=c)
    tp.line([f(0, 34), f(0, -70)], 3, (250, 240, 214))
    bx, by = x + 66 + ar * 0.3, 206 + ar
    tp.line([(bx - 20, by - 56), (bx + 14, by + 52)], 5, (240, 220, 180))
    tp.rect(312, 312, 416, 340, fill=(90, 54, 34), outline=(12, 14, 20), w=4, r=12)
    n = int(32 * min(1, t / (TT["x"] + 0.3))) if TT else int((t * 7) % 33)
    tp.text(364, 292, "US$ %d" % n, "arialblack", 30, (120, 230, 130))
    u = (t * 1.1) % 1
    if n < 32:
        tp.circle(364, 262 + 56 * u, 8, fill=(255, 210, 90))
    P.notas(tp, t, 60, 170, 190, 96, 3, AC, 0.7)


SPEC = P.spec(
    321, "cian", "vals", ['UN GENIO TOCÓ', 'EN EL SUBTE Y', 'CASI NADIE PARÓ'], 'Era Joshua', 'nadie', '¡NADIE!',
    fondos=[(None, 134), ('En cuarenta', 147), ('Junto', 91)],
    poses=[(None, 'señala'), ('nadie', 'susto'), ('Era Joshua', 'explica'), ('En cuarenta', 'explica'), ('Junto', 'susto'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Era Joshua', 'En cuarenta', 'JOSHUA BELL,', 'WASHINGTON, 2007'), ('En cuarenta', 'Junto', 'MÁS DE 1.000', 'PERSONAS APURADAS'), ('Junto', 'Vos', 'JUNTÓ APENAS', '32 DÓLARES')],
    preg=('Vos', '¿Vos te hubieras', 'frenado?'),
    lado='der', transicion='persiana', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'treinta y dos'})
