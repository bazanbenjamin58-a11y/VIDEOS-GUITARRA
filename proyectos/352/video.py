"""352 El salmo que escribió un pastor de verdad."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=352, nombre='El salmo que escribió un pastor de verdad', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 70),
           texto='¡El salmo más famoso lo escribió alguien que cuidaba ovejas de verdad! Antes de ser rey, David era pastor. Enfrentó a un león, y a un oso, para salvar a su rebaño. Por eso, cuando canta el Señor es mi pastor, sabe lo que dice. ¿Qué parte del salmo veintitrés te sabés?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "SALMO 23", AC)
    tp.poly([(24, 356), (24, 262)] + [(24 + i * 14.4, 262 - 22 * math.sin(i * 0.2)) for i in range(31)] + [(456, 356)], fill=(140, 206, 110))
    tp.poly([(24, 356), (24, 304)] + [(24 + i * 14.4, 304 + 12 * math.sin(i * 0.26 + 1)) for i in range(31)] + [(456, 356)], fill=(110, 182, 88))

    def oveja(x, y, s, f):
        b = 3 * abs(math.sin(t * 3 + f))
        y -= b
        for d in (-13, -4, 8, 16):
            tp.line([(x + d * s, y + 14 * s), (x + d * s, y + 30 * s + b)], 5 * s, (60, 50, 50))
        for dx, dy, r in ((-16, 2, 13), (-6, -9, 14), (8, -9, 14), (18, 2, 13), (8, 10, 13), (-7, 10, 13)):
            tp.circle(x + dx * s, y + dy * s, (r + 3) * s, fill=TINTA)
        for dx, dy, r in ((-16, 2, 13), (-6, -9, 14), (8, -9, 14), (18, 2, 13), (8, 10, 13), (-7, 10, 13), (0, 0, 14)):
            tp.circle(x + dx * s, y + dy * s, r * s, fill=(250, 250, 246))
        tp.ellipse(x + 20 * s, y - 16 * s, x + 42 * s, y + 8 * s, fill=(60, 50, 50))
        tp.circle(x + 34 * s, y - 6 * s, 2.6 * s, fill=WHITE)
    oveja(82, 300, 1.05, 0)
    oveja(186, 322, 1.2, 1.4)
    P.monigote(tp, 292, 344, 1.5, (190, 120, 60), pelo=(130, 66, 26), brazos=(60, 96), pant=(190, 120, 60))
    tp.line([(352, 344), (346, 164), (358, 142), (378, 142), (386, 160)], 9, TINTA)
    tp.line([(352, 344), (346, 164), (358, 142), (378, 142), (386, 160)], 5, (170, 110, 50))
    k = 0.5 + 0.5 * math.sin(t * 1.6)
    for i, (x, y, c) in enumerate(((424, 180, (200, 140, 50)), (424, 300, (110, 74, 50)))):
        x -= 8 * k
        for s in (-1, 1):
            tp.circle(x + s * 17, y - 20, 9, fill=c, outline=TINTA, w=3)
        if i == 0:
            for q in range(12):
                tp.circle(x + 27 * math.cos(q * math.pi / 6), y + 27 * math.sin(q * math.pi / 6), 9, fill=(150, 84, 30))
        tp.circle(x, y, 25, fill=c, outline=TINTA, w=3)
        for s in (-1, 1):
            tp.line([(x + s * 14, y - 11), (x + s * 5, y - 6)], 4, TINTA)
            tp.circle(x + s * 8, y - 2, 3.4, fill=TINTA)
        tp.poly([(x - 9, y + 9), (x - 4, y + 15), (x, y + 9), (x + 4, y + 15), (x + 9, y + 9)], fill=WHITE, outline=TINTA, w=2)
    P.notas(tp, t, 120, 240, 214, 110, 3, AC, 0.8)


SPEC = P.spec(
    352, "verde", "folk", ['EL SALMO MÁS', 'FAMOSO ES DE', 'UN PASTOR'], 'Antes', 'verdad', '¡DE VERDAD!',
    fondos=[(None, 138), ('Enfrento', 133), ('Por eso', 164)],
    poses=[(None, 'señala'), ('verdad', 'susto'), ('Antes', 'explica'), ('Enfrento', 'susto'), ('Por eso', 'festeja'), ('Que parte', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Antes', 'Enfrento', 'DAVID CUIDABA', 'OVEJAS'), ('Enfrento', 'Por eso', 'ENFRENTÓ A UN', 'LEÓN Y A UN OSO'), ('Por eso', 'Que parte', 'EL SEÑOR ES', 'MI PASTOR')],
    preg=('Que parte', '¿Qué parte del', 'salmo te sabés?'),
    lado='izq', transicion='barrido', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
