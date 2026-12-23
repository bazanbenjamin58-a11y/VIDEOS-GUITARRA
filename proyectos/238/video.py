"""238 La bendición que cantó el mundo encerrado."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=238, nombre='La bendición que cantó el mundo encerrado', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 58),
           texto='¡La escribieron en un día, y la cantó el mundo entero! La Bendición salió en febrero de dos mil veinte, y la letra viene de la Biblia: Números seis, el Señor te bendiga y te guarde. Semanas después, con todos encerrados, la grabaron más de cien coros virtuales. ¿La cantaste vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "NÚMEROS 6:24-26", AC, m=37)
    pl = ((236, 188, 150), (122, 80, 54), (206, 150, 110), (90, 58, 42), (244, 204, 170), (166, 112, 76))
    pe = ((52, 34, 26), (20, 16, 16), (30, 22, 20), (18, 14, 14), (196, 140, 70), (70, 44, 30))
    ro = ((226, 90, 80), (250, 180, 60), (70, 150, 220), (120, 190, 110), (190, 110, 200), (240, 130, 60))
    fo = ((206, 232, 240), (250, 226, 200), (222, 214, 244), (214, 238, 214), (250, 214, 220), (226, 230, 236))
    n = min(6, 1 + int((t * 0.7 % 1.7) * 7))
    for j in range(6):
        x, y = 122 + (j % 3) * 132, 138 + (j // 3) * 116
        if j >= n:
            tp.rect(x - 60, y - 50, x + 60, y + 50, fill=(60, 84, 92), outline=TINTA, w=4, r=8)
            tp.circle(x, y, 13, fill=(110, 140, 148))
            continue
        tp.rect(x - 60, y - 50, x + 60, y + 50, fill=fo[j], outline=TINTA, w=4, r=8)
        b = 2.5 * math.sin(t * 5 + j)
        tp.poly([(x - 38, y + 47), (x - 32, y + 28 + b), (x - 10, y + 18 + b), (x + 10, y + 18 + b), (x + 32, y + 28 + b), (x + 38, y + 47)], fill=ro[j])
        tp.circle(x, y - 6 + b, 24, fill=pe[j])
        tp.ellipse(x - 19, y - 24 + b, x + 19, y + 19 + b, fill=pl[j])
        for d in (-7, 7):
            tp.arc(x + d, y - 3 + b, 4, 180, 360, 2.5, (30, 24, 24))
        m = 2 + 5 * abs(math.sin(t * 6 + j * 0.4))
        tp.ellipse(x - 6, y + 8 - m + b, x + 6, y + 8 + m + b, fill=(130, 34, 44))
    P.notas(tp, t, 60, 430, 330, 90, 3, AC, 0.6)
    tp.text(250, 338, "EL SEÑOR TE BENDIGA", "arialblack", 27, TINTA)


SPEC = P.spec(
    238, "turquesa", "epica", ['ESCRITA EN UN DÍA', 'Y CANTADA EN', 'TODO EL MUNDO'], 'La Bendicion', 'mundo', '¡TODO EL MUNDO!',
    fondos=[(None, 81), ('Numeros', 107), ('encerrados', 99)],
    poses=[(None, 'señala'), ('mundo', 'festeja'), ('La Bendicion', 'explica'), ('Numeros', 'explica'), ('coros', 'festeja'), ('cantaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('La Bendicion', 'Semanas', 'LA LETRA SALE DE', 'NÚMEROS 6'), ('Semanas', 'coros', 'TODOS', 'ENCERRADOS'), ('coros', 'cantaste', 'MÁS DE 100', 'COROS VIRTUALES')],
    preg=('cantaste', '¿La cantaste', 'vos?'),
    lado='izq', transicion='persiana', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
