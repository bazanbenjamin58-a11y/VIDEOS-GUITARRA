"""288 Micrófonos en tubos de labial."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=288, nombre='Micrófonos en tubos de labial', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 62),
           texto='¡Los micrófonos de esta guitarra van adentro de tubos de lápiz labial! En los años cincuenta, Nathan Daniel quería hacer guitarras baratas. Usó madera prensada y tubos de labiales, que ya venían cromados. Sonaban brillantes y distintas, ¡y ese modelo se sigue fabricando! ¿Te animás a tocar una?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "TUBO DE LABIAL", AC)
    u = P.ida_vuelta(t, 0.7, 0.9)
    sube = 62 * (1 - u)
    tp.poly([(88, 232 - sube), (88, 196 - sube), (120, 176 - sube), (136, 184 - sube), (136, 232)], fill=(226, 40, 84), outline=WHITE, w=3)
    tp.rect(82, 214, 142, 262, fill=(232, 236, 244), outline=(120, 126, 142), w=4)
    tp.rect(72, 258, 152, 344, fill=(176, 184, 200), outline=(120, 126, 142), w=4, r=6)
    tp.rect(82, 264, 94, 338, fill=WHITE, r=4)
    tp.line([(176, 246), (214, 246)], 9, AC)
    tp.poly([(212, 230), (236, 246), (212, 262)], fill=AC)
    tp.rect(254, 104, 450, 350, fill=(46, 150, 160), outline=WHITE, w=4, r=22)
    for j, y in enumerate((172, 282)):
        tp.rect(276, y - 19, 428, y + 19, fill=(214, 220, 232), outline=(110, 116, 132), w=4, r=19)
        tp.rect(290, y - 11, 414, y - 4, fill=WHITE, r=4)
        tp.circle(352 + 48 * math.sin(t * 2 + j * 2), y - 7, 6, fill=WHITE)
    for i in range(6):
        x = 294 + i * 23
        tp.line([(x + 3.4 * math.sin(k * 0.9 + t * 40 + i) * math.sin(math.pi * k / 16), 106 + 242 * k / 16) for k in range(17)], 3, (255, 240, 190))


SPEC = P.spec(
    288, "violeta", "rock", ['SUS MICRÓFONOS', 'VAN EN TUBOS DE', 'LÁPIZ LABIAL'], 'cincuenta', 'labial', '¡LABIALES!',
    fondos=[(None, 120), ('Uso', 80), ('Sonaban', 83)],
    poses=[(None, 'señala'), ('labial', 'susto'), ('cincuenta', 'explica'), ('Uso', 'explica'), ('Sonaban', 'festeja'), ('animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('cincuenta', 'Uso', 'GUITARRAS BARATAS', 'PARA TODOS'), ('Uso', 'Sonaban', 'MADERA PRENSADA', 'Y TUBOS CROMADOS'), ('Sonaban', 'animas', 'DANELECTRO:', 'SONIDO BRILLANTE')],
    preg=('animas', '¿Te animás', 'a tocar una?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
