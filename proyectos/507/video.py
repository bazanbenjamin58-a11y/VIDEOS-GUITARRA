"""507 La isla donde se habla silbando."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=507, nombre='La isla donde se habla silbando', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 70),
           texto='¡En esta isla hablan silbando! En La Gomera, en Canarias, los barrancos son tan hondos que era más fácil silbar que caminar. Y no son señales: ¡es español, dicho con silbidos! Dos sonidos hacen de vocales, y cuatro, de consonantes. Hoy los chicos lo aprenden en la escuela. ¿Qué silbarías vos?')


def dibujo(tp, w, h, t, ki):
    B = (24, 52, 36)
    k = P.paso(t, TT, "x", dur=0.4)
    P.tit(tp, w, "DE BARRANCO A BARRANCO", AC, m=31)
    tp.rect(28, 82, 452, 362, fill=(186, 226, 244))
    tp.circle(238, 132, 25 + 1.5 * math.sin(t * 2), fill=(255, 224, 120))
    tp.poly([(150, 362), (190, 206), (240, 170), (296, 214), (330, 362)], fill=(150, 196, 170))
    tp.poly([(28, 214), (92, 206), (146, 226), (168, 280), (196, 362), (28, 362)], fill=(94, 160, 92), outline=B, w=4)
    tp.poly([(452, 206), (392, 200), (336, 222), (312, 284), (284, 362), (452, 362)], fill=(94, 160, 92), outline=B, w=4)
    for y in (252, 292, 330):
        tp.line([(30, y), (140 + (y - 252) * 0.45, y + 4)], 3, (70, 130, 74))
        tp.line([(450, y), (346 - (y - 252) * 0.42, y + 4)], 3, (70, 130, 74))
    tp.poly([(196, 362), (232, 340), (258, 346), (284, 362)], fill=(90, 160, 210))
    ida = (t % 5.0) < 2.5
    u = (t % 2.5) / 2.5
    # los dos silbadores
    for i, (x, y, ro, d) in enumerate(((84, 210, (220, 90, 60), 1), (398, 204, (70, 110, 190), -1))):
        act = ida == (i == 0) and u < 0.72
        P.monigote(tp, x, y, 0.86, ro, pelo=((70, 46, 30), (40, 30, 26))[i], brazos=(22, 118) if d > 0 else (118, 22), boca=0, pant=(110, 90, 70))
        tp.circle(x + d * 6, y - 76 + 1, 4 + (1.5 * math.sin(t * 30) if act else 0), fill=(150, 60, 60), outline=B, w=2)
        if act:
            for r in (14, 24, 34):
                tp.arc(x + d * 8, y - 76, r + 4 * ((t * 4) % 1), -32 if d > 0 else 148, 32 if d > 0 else 212, 4, AC)
    # el silbido cruza
    x0, x1 = (126, 352) if ida else (352, 126)
    fr = min(1, u / 0.72)
    n = 34
    fre = ("SÍ", "¿VENÍS?")[ida]
    pts = []
    for q in range(n + 1):
        v_ = q / n
        if v_ <= fr:
            pts.append((x0 + (x1 - x0) * v_, 150 - 34 * math.sin(math.pi * v_) + 12 * math.sin(v_ * 22 + (0 if ida else 2)) * (1 - 0.3 * v_)))
    if len(pts) > 1:
        tp.line(pts, 9, WHITE)
        tp.line(pts, 5, AC)
    if u > 0.5:
        cx = 316 if ida else 164
        tp.rect(cx - 62, 226, cx + 62, 268, fill=WHITE, outline=B, w=4, r=12)
        tp.text(cx, 247, fre, "arialblack", 25, B)
    if k > 0.5:
        for i in range(6):
            cx = 66 + i * 70
            tp.circle(cx, 334, 19, fill=(255, 214, 90) if i < 2 else (110, 190, 240), outline=B, w=4)
            tp.line([(cx - 10, 334 + (4 if i % 2 else -4)), (cx, 334 - (5 if i % 3 else -5)), (cx + 10, 334 + (-4 if i % 2 else 4))], 4, B)


SPEC = P.spec(
    507, "verde", "folk", ['EN ESTA ISLA', 'HABLAN', 'SILBANDO'], 'Gomera', 'silbando', '¡FIUUU!',
    fondos=[(None, 133), ('Canarias', 160), ('escuela', 107)],
    poses=[(None, 'señala'), ('silbando', 'susto'), ('Gomera', 'explica'), ('señales', 'festeja'), ('Dos sonidos', 'explica'), ('silbarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Gomera', 'señales', 'LA GOMERA,', 'ISLAS CANARIAS'), ('señales', 'Hoy', '2 SILBIDOS: VOCALES', '4: CONSONANTES'), ('Hoy', 'silbarias', 'SE ENSEÑA EN', 'LAS ESCUELAS')],
    preg=('silbarias', '¿Qué', 'silbarías vos?'),
    lado='izq', transicion='fundido', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Dos sonidos'})
