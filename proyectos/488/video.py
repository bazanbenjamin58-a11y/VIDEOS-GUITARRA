"""488 La música del Tetris tiene más de 150 años."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=488, nombre='La música del Tetris tiene más de 150 años', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 70),
           texto='¡La música del Tetris tiene más de ciento cincuenta años! Es una canción rusa, Korobéiniki, y la letra sale de un poema. Un vendedor ambulante le regatea a una chica, ¡y se enamoran! En mil novecientos ochenta y nueve sonó en el Game Boy. ¿Te animás a sacarla?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "NIVEL 1861", AC, m=44)
    B = (10, 16, 30)
    tp.rect(40, 82, 272, 362, fill=(16, 24, 46), outline=AC, w=5, r=6)
    cols = ((90, 210, 240), (250, 200, 70), (170, 110, 230), (110, 210, 120), (240, 100, 90), (90, 130, 240), (250, 150, 60))
    z = 27.5
    X = lambda c: 46 + c * z
    Y = lambda f: 86 + f * z

    def bloque(c, f, col):
        if f < 0:
            return
        tp.rect(X(c) + 1, Y(f) + 1, X(c) + z - 1, Y(f) + z - 1, fill=col, outline=B, w=2, r=4)
        tp.line([(X(c) + 6, Y(f) + 7), (X(c) + z - 8, Y(f) + 7)], 3, P.lerp3(col, WHITE, 0.6))
    fondo_ = ("44.55266", "41155.66", "41133.22", "71333.22")
    for i, fila in enumerate(fondo_):
        for j, ch in enumerate(fila):
            if ch != ".":
                bloque(j, 6 + i, cols[int(ch) - 1])
    piezas = (((0, 0), (1, 0), (2, 0), (1, 1)), ((0, 0), (0, 1), (1, 1), (2, 1)), ((0, 0), (1, 0), (1, 1), (2, 1)))
    k = int(t / 1.9) % 3
    u = (t / 1.9) % 1
    f0 = int(u * 7) - 1
    c0 = (2, 4, 1)[k]
    for a, b in piezas[k]:
        bloque(c0 + a, f0 + b, cols[(2, 5, 4)[k]])
    P.monigote(tp, 330, 352, 0.92, (190, 60, 50), pelo=(120, 80, 40), brazos=(60, 100 + 14 * math.sin(t * 5)), boca=0.5 + 0.4 * math.sin(t * 10), pant=(60, 70, 110))
    tp.poly([(304, 262), (356, 262), (350, 246), (310, 246)], fill=(60, 40, 30), outline=B, w=3)
    P.monigote(tp, 412, 352, 0.92, (60, 150, 150), pelo=(200, 120, 60), brazos=(20, 24), pant=(190, 90, 120))
    tp.poly([(346, 322), (396, 322), (388, 352), (354, 352)], fill=(200, 150, 90), outline=B, w=4)
    tp.arc(371, 324, 22, 180, 360, 5, (150, 100, 50))
    for d, col in ((-12, (230, 80, 90)), (2, (240, 200, 80)), (14, (90, 170, 230))):
        tp.circle(371 + d, 320, 8, fill=col, outline=B, w=2)
    P.notas(tp, t, 300, 440, 226, 108, 5, AC, 0.8)
    if P.paso(t, TT, "amor") > 0.5:
        P.corazon(tp, 372, 236 - 5 * math.sin(t * 6), 20 + 2 * math.sin(t * 8), (240, 90, 110))


SPEC = P.spec(
    488, "cian", "pop", ['LA DEL TETRIS', 'TIENE MÁS DE', '150 AÑOS'], 'rusa', 'ciento', '¡DE 1861!',
    fondos=[(None, 99), ('vendedor', 101), ('Game', 141)],
    poses=[(None, 'señala'), ('ciento', 'susto'), ('rusa', 'explica'), ('vendedor', 'explica'), ('enamoran', 'festeja'), ('animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('rusa', 'vendedor', 'KOROBÉINIKI,', 'CANCIÓN RUSA'), ('vendedor', 'Game', 'UN VENDEDOR', 'Y UNA CHICA'), ('Game', 'animas', 'GAME BOY, 1989:', 'NO SE FUE MÁS')],
    preg=('animas', '¿Te animás', 'a sacarla?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'amor': 'enamoran'})
