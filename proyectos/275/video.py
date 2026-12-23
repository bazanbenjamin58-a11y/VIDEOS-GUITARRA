"""275 El salmo que es un abecedario."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=275, nombre='El salmo que es un abecedario', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 62),
           texto='¡Este salmo es un abecedario! El ciento diecinueve tiene ciento setenta y seis versículos. En hebreo, los primeros ocho empiezan todos con la misma letra, los ocho siguientes con la segunda, y así con las veintidós. Muchos creen que ayudaba a memorizarlo. ¿Vos cómo te aprendés una letra?')


def dibujo(tp, w, h, t, ki):
    n = int(t * 3.2) % 26
    P.tit(tp, w, "VERSÍCULO %d" % min(176, 8 * (n + 1)), AC)
    for i in range(22):
        x, y = 424 - (i % 6) * 73.5, 116 + (i // 6) * 66
        if i >= 18:
            x = 424 - (i % 6) * 73.5 - 73.5
        on, ya = i == n, i <= n
        z = 1.16 if on else 1
        tp.rect(x - 29 * z, y - 27 * z, x + 29 * z, y + 27 * z, fill=COLOR if on else ((206, 222, 252) if ya else (240, 243, 250)), outline=TINTA, w=4 if on else 3, r=9)
        tp.text(x, y, "אבגדהוזחטיכלמנסעפצקרשת"[i], "arialblack", 37 * z, TINTA if ya else (176, 186, 206))


SPEC = P.spec(
    275, "azul", "lofi", ['ESTE SALMO ES', 'UN', 'ABECEDARIO'], 'diecinueve', 'abecedario', '¡UN ABECEDARIO!',
    fondos=[(None, 107), ('hebreo', 95), ('Muchos', 99)],
    poses=[(None, 'señala'), ('abecedario', 'susto'), ('diecinueve', 'explica'), ('hebreo', 'explica'), ('veintidos', 'festeja'), ('Muchos', 'explica'), ('Vos como', 'señala')],
    dibujo=dibujo,
    tarjetas=[('diecinueve', 'siguientes', 'SALMO 119:', '176 VERSÍCULOS'), ('siguientes', 'Muchos', '22 LETRAS POR 8:', '176'), ('Muchos', 'Vos como', 'UN TRUCO PARA', 'LA MEMORIA')],
    preg=('Vos como', '¿Cómo te aprendés', 'una letra?'),
    lado='der', transicion='persiana', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
