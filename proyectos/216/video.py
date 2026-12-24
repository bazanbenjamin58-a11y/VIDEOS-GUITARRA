"""216 La guitarra hecha con un pallet."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=216, nombre='La guitarra hecha con un pallet', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 66),
           texto='¡Esta guitarra salió de un pallet! Bob Taylor quería demostrar que no todo es la madera cara. Agarró un pallet viejo, de roble, y una tabla común de obra. Los trabajó como si fueran un tesoro, y armó una acústica de verdad. ¡Y sonaba bien! ¿Vos la comprarías?')


def dibujo(tp, w, h, t, ki):
    k = P.paso(t, TT, "x")
    P.tit(tp, w, "ANTES" if k < 0.5 else "DESPUÉS", ROJO if k < 0.5 else AC)
    if k < 0.5:
        s = 1 - 2 * k
        f = P.giro(240, 222, s, 40 * k)
        for x in (-140, 0, 140):
            tp.poly([f(x - 14, -108), f(x + 14, -108), f(x + 14, 122), f(x - 14, 122)], fill=(140, 98, 54), outline=TINTA, w=4)
        for i in range(5):
            y = -92 + i * 47
            tp.poly([f(-172, y - 15), f(172, y - 15), f(172, y + 15), f(-172, y + 15)], fill=((206, 160, 100), (190, 142, 84), (214, 170, 112))[i % 3], outline=TINTA, w=4)
            for x in (-140, 0, 140):
                tp.circle(*f(x - 6, y), 3.5, fill=(80, 60, 44))
                tp.circle(*f(x + 6, y), 3.5, fill=(80, 60, 44))
            tp.line([f(-110, y + 4), f(-60, y + 1), f(-30, y + 5)], 2, (150, 108, 62))
    else:
        s = 2 * k - 1
        guitar(tp, 214, 276, 0.45 * s, 24, "acustica")
        for j in range(8):
            q = j * math.pi / 4 + t
            tp.line([(250 + 150 * s * math.cos(q), 220 + 118 * s * math.sin(q)), (250 + 176 * s * math.cos(q), 220 + 138 * s * math.sin(q))], 6, COLOR if j % 2 else AC)
        if s > 0.9:
            P.notas(tp, t, 60, 130, 330, 120, 3, AC)


SPEC = P.spec(
    216, "verde", "folk", ['ESTA GUITARRA', 'SALIÓ DE UN', 'PALLET'], 'Bob', 'pallet', '¡UN PALLET!',
    fondos=[(None, 80), ('Bob', 158), ('sonaba', 87)],
    poses=[(None, 'señala'), ('pallet', 'susto'), ('Bob', 'explica'), ('Agarro', 'explica'), ('sonaba', 'festeja'), ('comprarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Bob', 'Agarro', 'NO TODO ES LA', 'MADERA CARA'), ('Agarro', 'sonaba', 'ROBLE DE PALLET', 'Y TABLA DE OBRA'), ('sonaba', 'comprarias', '1995', 'Y SONABA BIEN')],
    preg=('comprarias', '¿Vos la', 'comprarías?'),
    lado='izq', transicion='persiana', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Los trabajo'})
