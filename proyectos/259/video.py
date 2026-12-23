"""259 A los perros les gusta el reggae."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=259, nombre='A los perros les gusta el reggae', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 60),
           texto='¡A los perros les gusta el reggae! En la universidad de Glasgow les pusieron distintos estilos a los perros de un refugio, y les midieron el corazón. Con reggae y rock suave se relajaban más que con los otros. Probalo con el tuyo: tocale lento y suave. ¿Qué hace tu perro cuando tocás?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "MODO RELAX", AC)
    for i, c in enumerate(((226, 60, 50), (250, 200, 50), (60, 160, 80))):
        tp.rect(24, 88 + i * 13, 456, 101 + i * 13, fill=c)
    b = 4 * math.sin(t * 3.1)
    pe, os_, cl = (206, 140, 76), (150, 92, 46), (250, 232, 206)
    q = 24 * math.sin(t * 9)
    tp.line([(104, 298), (72, 268), (58 + q, 234)], 17, TINTA)
    tp.line([(104, 298), (72, 268), (58 + q, 234)], 10, pe)
    tp.ellipse(88, 214, 236, 350, fill=pe, outline=TINTA, w=5)
    tp.ellipse(134, 246, 206, 346, fill=cl)
    for x in (128, 184):
        tp.rect(x, 316, x + 42, 354, fill=pe, outline=TINTA, w=4, r=14)
    hx, hy = 164 + b, 194
    tp.ellipse(hx - 56, hy - 54, hx + 56, hy + 48, fill=pe, outline=TINTA, w=5)
    for d in (-1, 1):
        f = P.giro(hx + d * 46, hy - 34, 1, -d * (18 + 5 * math.sin(t * 3)))
        tp.poly([f(-14, -10), f(14, -10), f(20, 40), f(0, 62), f(-20, 40)], fill=os_, outline=TINTA, w=4)
        tp.arc(hx + d * 20, hy - 8, 10, 195, 345, 5, TINTA)
        tp.rect(hx + d * 60 - 11, hy - 26, hx + d * 60 + 11, hy + 16, fill=(60, 160, 80), outline=TINTA, w=3, r=9)
    tp.arc(hx, hy - 20, 63, 190, 350, 9, (60, 160, 80))
    tp.ellipse(hx - 26, hy + 2, hx + 26, hy + 42, fill=cl)
    tp.ellipse(hx - 12, hy + 2, hx + 12, hy + 18, fill=TINTA)
    tp.arc(hx, hy + 20, 11, 20, 160, 4, TINTA)
    tp.poly([(hx - 7, hy + 30), (hx + 7, hy + 30), (hx + 6, hy + 46), (hx, hy + 51), (hx - 6, hy + 46)], fill=(240, 110, 120))
    tp.rect(268, 156, 452, 262, fill=(24, 32, 38), outline=TINTA, w=4, r=10)
    pts = []
    for i in range(60):
        a = i / 59
        v_ = (a * 2.2 - t * 0.55) % 1
        y = 212
        if 0.44 < v_ < 0.5:
            y -= 620 * (v_ - 0.44)
        elif 0.5 <= v_ < 0.56:
            y -= 37 - 860 * (v_ - 0.5)
        elif 0.56 <= v_ < 0.6:
            y += 14 - 350 * (v_ - 0.56)
        pts.append((276 + 168 * a, y))
    tp.line(pts, 5, (120, 240, 140))
    P.corazon(tp, 290, 306, 21 + 4 * max(0, math.sin(t * 3.4)), (226, 60, 70))
    tp.text(388, 306, "TRANQUI", "arialblack", 25, TINTA)
    P.notas(tp, t, 36, 84, 210, 128, 2, AC, 0.7)


SPEC = P.spec(
    259, "naranja", "reggae", ['A LOS PERROS', 'LES GUSTA', 'EL REGGAE'], 'Glasgow', 'reggae', '¡REGGAE!',
    fondos=[(None, 92), ('Glasgow', 111), ('Probalo', 120)],
    poses=[(None, 'señala'), ('reggae', 'festeja'), ('Glasgow', 'explica'), ('corazon', 'explica'), ('relajaban', 'festeja'), ('Probalo', 'explica'), ('Que hace', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Glasgow', 'relajaban', 'LES MIDIERON', 'EL CORAZÓN'), ('relajaban', 'Probalo', 'REGGAE Y', 'ROCK SUAVE'), ('Probalo', 'Que hace', 'TOCALE LENTO', 'Y SUAVE')],
    preg=('Que hace', '¿Qué hace tu perro', 'cuando tocás?'),
    lado='izq', transicion='persiana', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
