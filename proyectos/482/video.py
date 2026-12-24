"""482 Los que tocan con números."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=482, nombre='Los que tocan con números', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 66),
           texto='¡En Nashville graban canciones que escucharon una sola vez! El truco: en lugar de acordes, anotan números. El uno es el acorde principal; el cuatro y el cinco lo acompañan. Si piden otro tono, ¡el papel no cambia! Con uno, cuatro y cinco tenés miles de temas. ¿Lo probaste?')


def dibujo(tp, w, h, t, ki):
    tonos = (("SOL", ("Sol", "Do", "Re")), ("DO", ("Do", "Fa", "Sol")), ("LA", ("La", "Re", "Mi")))
    k = P.fase(t, TT, ("b", "c"), 3)
    f = max(0, min(0.99, (t - (0, TT.get("b", 3), TT.get("c", 6))[k]) / 3))
    P.tit(tp, w, "TONO: " + tonos[k][0], AC, m=44)
    B = (20, 40, 32)
    cols = ((255, 214, 90), (130, 220, 255), (255, 150, 130))
    pas = int(t * 2) % 4
    seq = (0, 1, 2, 0)
    for i in range(4):
        x = 78 + i * 108
        n = seq[i]
        on = i == pas
        r = 40 + (5 if on else 0)
        tp.rect(x - r, 142 - r, x + r, 142 + r, fill=cols[n] if on else (40, 70, 56), outline=cols[n], w=5, r=13)
        tp.text(x, 141, str((1, 4, 5)[n]), "arialblack", 56 if on else 50, B if on else cols[n])
        tp.poly([(x - 9, 196), (x + 9, 196), (x, 208)], fill=(170, 200, 180))
        e = smooth(min(1, max(0, f / 0.18)))
        a = tonos[k][1][n]
        tp.rect(x - 41, 216, x + 41, 262, fill=P.lerp3((255, 255, 250), (226, 240, 230), 1 - e), outline=cols[n], w=4, r=9)
        tp.text(x, 239, a, "arialblack", 28 * (0.7 + 0.3 * e), (30, 50, 44))
    tp.line([(36, 284), (444, 284)], 3, (90, 130, 108))
    for i, (tx, x) in enumerate((("EL PAPEL NO CAMBIA", 306),)):
        tp.text(x, 304, tx, "arialblack", 19, WHITE)
        tp.text(x, 330, "CAMBIAN LOS ACORDES", "arialblack", 16, (170, 220, 190))
    guitar(tp, 86, 340, 0.13, 90, "acustica") if False else None
    z = 1 + 0.05 * math.sin(t * 8)
    tp.circle(104, 322, 26 * z, fill=(240, 196, 160), outline=B, w=4)
    tp.poly([(58, 306), (150, 306), (134, 298), (126, 276), (82, 276), (74, 298)], fill=(190, 140, 80), outline=B, w=4)
    tp.line([(76, 298), (132, 298)], 6, (120, 60, 40))
    for d in (-9, 9):
        tp.arc(104 + d, 322, 4.5, 200, 340, 3, B)
    tp.arc(104, 330, 8, 10, 170, 3, B)
    P.nota(tp, 160, 334 - 6 * abs(math.sin(t * 4)), 0.7, AC)


SPEC = P.spec(
    482, "pizarra", "folk", ['TOCAN SIN', 'ACORDES: SOLO', 'CON NÚMEROS'], 'truco', 'sola', '¡A LA PRIMERA!',
    fondos=[(None, 87), ('piden', 82), ('miles', 88)],
    poses=[(None, 'señala'), ('sola', 'susto'), ('truco', 'explica'), ('piden', 'explica'), ('papel', 'festeja'), ('Lo probaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('truco', 'piden', '1 = EL ACORDE', 'PRINCIPAL'), ('piden', 'miles', 'OTRO TONO,', 'MISMO PAPEL'), ('miles', 'Lo probaste', '1 - 4 - 5: MILES', 'DE TEMAS')],
    preg=('Lo probaste', '¿Lo', 'probaste?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'piden otro', 'c': 'Con uno'})
