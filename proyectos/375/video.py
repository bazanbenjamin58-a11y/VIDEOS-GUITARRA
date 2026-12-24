"""375 Bajá tres cuerdas y sonás a Irlanda."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=375, nombre='Bajá tres cuerdas y sonás a Irlanda', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 66),
           texto='¡Aflojá tres cuerdas, y tu guitarra suena a castillo! Bajá un tono la sexta, la segunda y la primera. Te queda Re, La, Re, Sol, La, Re. Rasgueá todo al aire, sin poner un dedo: ¡ya es una película! La hizo famosa el inglés Davey Graham, en los sesenta. ¿Te animás a desafinarla?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "RE LA RE SOL LA RE", AC)
    u = P.paso(t, TT, "x", dur=1.3)
    viejo, nuevo = "MI LA RE SOL SI MI".split(), "RE LA RE SOL LA RE".split()
    tp.rect(40, 176, 440, 356, fill=(236, 204, 150), outline=TINTA, w=5, r=12)
    tp.rect(40, 176, 440, 196, fill=(90, 54, 34), outline=TINTA, w=3)
    g = (t * 1.2) % 1
    for i in range(6):
        x = 76 + i * 66
        cambia = viejo[i] != nuevo[i]
        a = 6 * (1 - g) * (1 if u > 0.8 or u < 0.2 else 0.2)
        tp.line([(x + a * math.sin(math.pi * k / 14) * math.sin(t * 50 + i + k), 188 + 164 * k / 14) for k in range(15)], 6 - i * 0.7, (130, 90, 50) if i < 3 else (150, 150, 160))
        y = 118 + (14 * u if cambia else 0)
        col = P.lerp3((250, 250, 244), (255, 200, 80), u) if cambia else (230, 238, 228)
        tp.circle(x, y, 29, fill=col, outline=AC if cambia else TINTA, w=5 if cambia else 3)
        tp.text(x, y, nuevo[i] if u > 0.5 else viejo[i], "arialblack", 21, TINTA)
        if cambia:
            k = (t * 1.4) % 1
            tp.poly([(x - 10, 158 + 6 * k), (x + 10, 158 + 6 * k), (x, 171 + 6 * k)], fill=(220, 70, 50))


SPEC = P.spec(
    375, "verde", "folk", ['AFLOJÁ TRES', 'CUERDAS Y SONÁS', 'A CASTILLO'], 'Baja', 'castillo', '¡A CASTILLO!',
    fondos=[(None, 132), ('Rasguea', 133), ('La hizo', 117)],
    poses=[(None, 'señala'), ('castillo', 'susto'), ('Baja', 'explica'), ('Rasguea', 'festeja'), ('La hizo', 'explica'), ('Te animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Baja', 'Te queda', 'UN TONO ABAJO:', '6ª, 2ª Y 1ª'), ('Te queda', 'La hizo', 'RE LA RE', 'SOL LA RE'), ('La hizo', 'Te animas', 'DAVEY GRAHAM,', 'AÑOS SESENTA')],
    preg=('Te animas', '¿Te animás a', 'desafinarla?'),
    lado='izq', transicion='circulo', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Baja un tono'})
