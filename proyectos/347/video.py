"""347 La canción para el mejor amigo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=347, nombre='La canción para el mejor amigo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 66),
           texto='¡David le escribió una canción a su mejor amigo, y mandó que todo su pueblo la aprendiera! Jonatán había muerto en la batalla, y David lloró cantando. Muchos la llaman El canto del arco, porque nombra el arco de Jonatán. ¿A qué amigo le escribirías una canción vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "EL CANTO DEL ARCO", AC)
    cx, cy = 118, 218
    c = (t * 0.8) % 1
    a = 9 * math.exp(-3 * c) * math.sin(t * 42)
    pts = [(cx + 78 * math.sin(q) * 0.9 - 18, cy - 124 * math.cos(q)) for q in [i * math.pi / 24 for i in range(25)]]
    pts = [(x + (6 if i in (0, 24) else 0) - (10 * math.exp(-((i - 12) / 3.2) ** 2)), y) for i, (x, y) in enumerate(pts)]
    tp.line(pts, 15, TINTA)
    tp.line(pts, 9, (176, 104, 48))
    tp.line(pts[10:15], 17, (110, 50, 30))
    y0, y1 = pts[0][1], pts[-1][1]
    tp.line([(pts[0][0] + a * math.sin(math.pi * k / 16), y0 + (y1 - y0) * k / 16) for k in range(17)], 4, (200, 60, 50))
    for j in range(3):
        u = (t * 0.55 + j / 3) % 1
        P.nota(tp, 96 - 40 * u, 236 - 96 * u + 10 * math.sin(6 * u), 0.7, AC) if u < 0.9 else None
    P.monigote(tp, 268, 348, 1.4, (62, 110, 170), pelo=(120, 60, 26), brazos=(70, 40), pant=(62, 110, 170))
    P.monigote(tp, 368, 348, 1.4, (190, 150, 70), pelo=(40, 28, 22), brazos=(40, 80), pant=(190, 150, 70))
    P.corazon(tp, 318, 146 + 5 * math.sin(t * 4), 20 + 2 * math.sin(t * 8), (206, 56, 60))
    tp.text(254, 126, "DAVID", "arialblack", 19, TINTA)
    tp.text(394, 126, "JONATÁN", "arialblack", 19, TINTA)


SPEC = P.spec(
    347, "lacre", "folk", ['UNA CANCIÓN', 'PARA SU MEJOR', 'AMIGO'], 'Jonatan', 'pueblo', '¡TODO EL PUEBLO!',
    fondos=[(None, 112), ('Muchos', 93), ('porque', 138)],
    poses=[(None, 'señala'), ('pueblo', 'susto'), ('Jonatan', 'explica'), ('Muchos', 'explica'), ('porque', 'festeja'), ('A que', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Jonatan', 'Muchos', 'DAVID LLORÓ', 'CANTANDO'), ('Muchos', 'porque', 'EL CANTO', 'DEL ARCO'), ('porque', 'A que', '2 SAMUEL 1', 'POR JONATÁN')],
    preg=('A que', '¿A qué amigo', 'le escribirías?'),
    lado='der', transicion='circulo', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
