"""384 Tu guitarra se puede rajar sola."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=384, nombre='Tu guitarra se puede rajar sola', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 68),
           texto='¡Tu guitarra se puede rajar sola, sin que nadie la toque! La madera respira: si el aire está muy seco, pierde agua, se achica, y se abre. Lo ideal es entre cuarenta y cinco y cincuenta y cinco por ciento de humedad. Guardala en el estuche, lejos de la estufa. ¿Dónde duerme la tuya?')


def dibujo(tp, w, h, t, ki):
    u = P.paso(t, TT, "x", "y")
    P.tit(tp, w, "AIRE SECO" if u > 0.5 else "AIRE JUSTO", (226, 90, 40) if u > 0.5 else AC, m=42)
    guitar(tp, 150, 284, 0.38, 0, "criolla")
    if u > 0.35:
        k = min(1, (u - 0.35) / 0.5)
        pts = [(150, 308), (145, 319), (154, 328), (148, 338)]
        n = max(2, int(1 + 3 * k))
        tp.line(pts[:n], 7, (70, 34, 14))
        for s in (-1, 1):
            tp.line([(150 + s * 62, 274), (150 + s * 80, 264)], 6, (226, 90, 40))
            tp.line([(150 + s * 64, 304), (150 + s * 84, 306)], 6, (226, 90, 40))
    cx, cy, r = 346, 206, 92
    tp.circle(cx, cy, r, fill=WHITE, outline=TINTA, w=6)
    for i in range(20):
        q0, q1 = math.radians(150 + i * 12), math.radians(150 + (i + 1) * 12)
        h = i * 5
        c = (240, 150, 70) if h < 40 else (90, 200, 110) if h < 60 else (80, 150, 230)
        tp.poly([(cx + 62 * math.cos(q0), cy + 62 * math.sin(q0)), (cx + 82 * math.cos(q0), cy + 82 * math.sin(q0)), (cx + 82 * math.cos(q1), cy + 82 * math.sin(q1)), (cx + 62 * math.cos(q1), cy + 62 * math.sin(q1))], fill=c)
    val = 50 - 32 * u + 1.5 * math.sin(t * 5)
    q = math.radians(150 + val * 2.4)
    tp.line([(cx - 12 * math.cos(q), cy - 12 * math.sin(q)), (cx + 66 * math.cos(q), cy + 66 * math.sin(q))], 7, (226, 50, 50))
    tp.circle(cx, cy, 10, fill=TINTA)
    tp.text(cx, cy + 50, "%d %%" % round(val), "arialblack", 28, TINTA)
    for j in range(4):
        k = (t * 0.7 + j / 4) % 1
        x = 256 + j * 60
        if u < 0.5:
            yy = 312 + 30 * k
            tp.poly(P.suave([(x, yy - 13), (x + 9, yy + 3), (x, yy + 11), (x - 9, yy + 3)]), fill=(80, 160, 240))
        else:
            tp.line([(x + 6 * math.sin(k * 6 + q2), 346 - 34 * k - 8 * q2) for q2 in range(3)], 6, (240, 130, 60))


SPEC = P.spec(
    384, "turquesa", "lofi", ['TU GUITARRA SE', 'PUEDE RAJAR', 'SOLA'], 'La madera', 'rajar', '¡CRAC!',
    fondos=[(None, 80), ('Lo ideal', 111), ('Guardala', 114)],
    poses=[(None, 'señala'), ('rajar', 'susto'), ('La madera', 'explica'), ('Lo ideal', 'explica'), ('Guardala', 'festeja'), ('Donde', 'señala')],
    dibujo=dibujo,
    tarjetas=[('La madera', 'Lo ideal', 'AIRE SECO =', 'MADERA QUE SE ABRE'), ('Lo ideal', 'Guardala', 'ENTRE 45 Y 55 %', 'DE HUMEDAD'), ('Guardala', 'Donde', 'EN EL ESTUCHE,', 'LEJOS DE LA ESTUFA')],
    preg=('Donde', '¿Dónde duerme', 'la tuya?'),
    lado='der', transicion='fundido', ambiente='hojas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'muy seco', 'y': 'Lo ideal'})
