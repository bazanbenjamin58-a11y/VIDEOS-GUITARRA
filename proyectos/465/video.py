"""465 El cuerno que inventó la palabra jubileo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=465, nombre='El cuerno que inventó la palabra jubileo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 66),
           texto='¡La palabra jubileo salió de un cuerno de carnero! En Levítico, cada cincuenta años se tocaba el cuerno por todo el país: se devolvían las tierras, y los esclavos quedaban libres. A ese cuerno le decían yobel. ¡De ahí viene jubileo! ¿Qué deuda te gustaría que te perdonen?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "YOBEL = JUBILEO", AC, m=39)
    B = (62, 34, 18)
    tp.rect(28, 80, 452, 362, fill=(255, 226, 160))
    P.rayos(tp, 316, 170, 60, 116 if False else 86, 16, (255, 240, 200), t * 0.4, 14)
    tp.poly([(28, 300), (120, 268), (220, 292), (330, 262), (452, 290), (452, 362), (28, 362)], fill=(232, 178, 104))
    s = 1 + 0.03 * math.sin(t * 9)
    g = P.giro(180, 246, s * 0.9, -4)
    ext = [(-128, 58), (-96, 66), (-52, 58), (-8, 36), (30, 0), (56, -42), (72, -74)]
    inn = [(126, -94), (104, -44), (72, 10), (30, 54), (-24, 84), (-84, 90), (-126, 74)]
    tp.poly([g(*p) for p in P.suave([(-130, 60), (-96, 66), (-52, 58), (-8, 36), (30, 0), (56, -42), (70, -78)], 9)[:49]] + [g(*p) for p in P.suave([(128, -96), (106, -44), (72, 12), (30, 54), (-24, 84), (-84, 90), (-130, 76)], 9)[:49]], fill=(196, 146, 92), outline=B, w=5)
    for k in range(8):
        a, b_ = ext[min(6, k * 6 // 7)], inn[6 - min(6, k * 6 // 7)]
    for (a, b_), (c, d) in (((-92, 66), (-88, 90)), ((-50, 58), (-28, 84)), ((-8, 37), (28, 55)), ((28, 2), (71, 12)), ((52, -36), (102, -38))):
        tp.line([g(a, b_), g((a + c) / 2 + 5, (b_ + d) / 2 + 4), g(c, d)], 4, (150, 104, 60))
    z = P.giro(*g(99, -87), s, -8 - 10)
    tp.poly([z(32 * math.cos(math.radians(q)), 13 * math.sin(math.radians(q))) for q in range(0, 360, 15)], fill=(90, 54, 34), outline=B, w=4)
    tp.circle(*g(-130, 68), 9, fill=(236, 206, 150), outline=B, w=4)
    mx, my = g(104, -100)
    for j in range(3):
        u = (t * 0.9 + j / 3) % 1
        tp.arc(mx, my + 8, 20 + 34 * u, -84, 0, 8 * (1 - u) + 2, P.lerp3(AC, (255, 226, 160), u))
    c = (t % 3) / 3
    ab = smooth(min(1, max(0, (t - TT["a"]) / 0.5 if TT else (c - 0.35) / 0.2)))
    c = 0 if TT and not 0 < t - TT["a"] < 1.3 else 0.5 if TT else c
    for k, d in enumerate((-1, 1)):
        x, y = 330 + d * (24 + 34 * ab), 306 - 20 * math.sin(math.pi * ab) + 14 * ab
        q = P.giro(x, y, 1, d * 50 * ab)
        tp.circle(*q(0, 0), 23, outline=B, w=15)
        tp.circle(*q(0, 0), 23, outline=(150, 156, 172), w=8)
        for i in range(1, 3):
            tp.ellipse(q(d * (18 + i * 17), 0)[0] - 12, q(d * (18 + i * 17), 0)[1] - 7, q(d * (18 + i * 17), 0)[0] + 12, q(d * (18 + i * 17), 0)[1] + 7, outline=B, w=7)
            tp.ellipse(q(d * (18 + i * 17), 0)[0] - 11, q(d * (18 + i * 17), 0)[1] - 6, q(d * (18 + i * 17), 0)[0] + 11, q(d * (18 + i * 17), 0)[1] + 6, outline=(176, 182, 196), w=3)
    if 0 < ab < 1 or 0.4 < c < 0.7:
        P.rayos(tp, 330, 300, 12, 36, 10, (255, 250, 230), 0, 6)
    tp.rect(40, 92, 148, 156, fill=WHITE, outline=B, w=4, r=10)
    tp.text(94, 113, "CADA", "arialblack", 16, B)
    tp.text(94, 137, "50 AÑOS", "arialblack", 17.5, AC)


SPEC = P.spec(
    465, "naranja", "folk", ['ESTE CUERNO', 'BORRABA TODAS', 'LAS DEUDAS'], 'Levitico', 'cuerno', '¡UN CUERNO!',
    fondos=[(None, 164), ('tierras', 94), ('yobel', 153)],
    poses=[(None, 'señala'), ('cuerno', 'susto'), ('Levitico', 'explica'), ('libres', 'festeja'), ('yobel', 'explica'), ('Que deuda', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Levitico', 'devolvian', 'LEVÍTICO 25:', 'CADA 50 AÑOS'), ('devolvian', 'yobel', 'TIERRAS DEVUELTAS', 'Y ESCLAVOS LIBRES'), ('yobel', 'Que deuda', 'YOBEL:', 'CUERNO DE CARNERO')],
    preg=('Que deuda', '¿Qué deuda te', 'perdonarían?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'libres'})
