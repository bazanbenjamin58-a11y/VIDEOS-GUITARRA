"""283 El dibujo que te dice qué acordes van."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=283, nombre='El dibujo que te dice qué acordes van', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 54),
           texto='¡Este dibujo te dice qué acordes van juntos! Se llama círculo de quintas. Elegí uno, por ejemplo Do. Los que tiene al lado, Fa y Sol, son sus mejores amigos: con esos tres ya armás una canción. ¿Te queda alto para cantar? Corré los tres un lugar, y listo. ¿En qué tono cantás vos?')


def dibujo(tp, w, h, t, ki):
    no = ("DO", "SOL", "RE", "LA", "MI", "SI", "FA#", "REb", "LAb", "MIb", "SIb", "FA")
    paso = t * 0.7
    i = int(paso)
    u = smooth(min(1, (paso % 1) * 3.4))
    c = (i - 1 + u) if i > 0 else 0
    act = i % 12
    P.tit(tp, w, "%s - %s - %s" % (no[(act - 1) % 12], no[act], no[(act + 1) % 12]), COLOR, m=42)
    x, y, r = 240, 222, 112
    tp.circle(x, y, r + 32, fill=(30, 36, 54), outline=(84, 96, 130), w=4)
    a0, a1 = (c - 1.5) * 30, (c + 1.5) * 30
    pts = [(x + (r + 30) * math.sin(math.radians(a0 + (a1 - a0) * q / 14)), y - (r + 30) * math.cos(math.radians(a0 + (a1 - a0) * q / 14))) for q in range(15)]
    tp.poly([(x, y)] + pts, fill=(34, 92, 120), outline=COLOR, w=5)
    for j, n in enumerate(no):
        a = math.radians(j * 30)
        px, py = x + r * math.sin(a), y - r * math.cos(a)
        cen = j == act
        ve = j in ((act - 1) % 12, (act + 1) % 12)
        tp.circle(px, py, 28 if cen else 23, fill=(255, 190, 70) if cen else (COLOR if ve else (58, 66, 92)), outline=WHITE, w=4 if cen or ve else 2)
        tp.text(px, py, n, "arialblack", (24 if cen else 20) if len(n) < 3 else 17, (24, 28, 42) if cen or ve else WHITE)
    tp.circle(x, y, 40, fill=(24, 28, 42), outline=COLOR, w=4)
    P.nota(tp, x - 8, y + 14, 0.85, COLOR)


SPEC = P.spec(
    283, "cian", "lofi", ['ESTE DIBUJO DICE', 'QUÉ ACORDES', 'VAN JUNTOS'], 'llama', 'juntos', '¡AHÍ ESTÁ!',
    fondos=[(None, 99), ('Elegi', 120), ('Corre', 87)],
    poses=[(None, 'señala'), ('juntos', 'festeja'), ('llama', 'explica'), ('amigos', 'festeja'), ('Te queda', 'explica'), ('En que', 'señala')],
    dibujo=dibujo,
    tarjetas=[('llama', 'amigos', 'CÍRCULO', 'DE QUINTAS'), ('amigos', 'Te queda', 'LOS TRES VECINOS', 'ARMAN UNA CANCIÓN'), ('Te queda', 'En que', 'CORRÉ LOS TRES', 'UN LUGAR')],
    preg=('En que', '¿En qué tono', 'cantás vos?'),
    lado='izq', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
