"""158 La falla que inventó el fuzz."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=158, nombre='La falla que inventó el fuzz', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 58),
           texto='Una consola se rompió… ¡y ayudó a inventar el fuzz! En Nashville grababan una canción country, y un canal fallado hizo sonar todo sucio. Dejaron la toma así, y fue número uno country en mil novecientos sesenta y uno. Después salió un pedal con ese sonido. ¿Vos la hubieras borrado?')


def dibujo(tp, w, h, t, ki):
    u = t % 2.8
    roto = (t >= TT["f"] or TT["r"] <= t < TT["r"] + 1.7) if TT else u > 1.2
    tp.text(w / 2, 46, "¡FUZZ!" if roto else "LIMPIO", "arialblack", 46, AC)
    pts = []
    for i in range(106):
        s = math.sin(i * 0.17 - t * 9)
        if roto:
            s = max(-1, min(1, s * 6)) * 0.85 + 0.12 * math.sin(i * 2.3 + t * 40)
        pts.append((30 + i * 4, 145 + 52 * s))
    tp.line(pts, 6, (255, 170, 60) if roto else (120, 230, 255))
    for i in range(6):
        x = 65 + i * 70
        malo = i == 3
        tp.rect(x - 7, 225, x + 7, 325, fill=(20, 12, 34), r=6)
        y = 275 + 28 * math.sin(t * 2 + i * 1.3)
        tp.rect(x - 24, y - 12, x + 24, y + 12, fill=(255, 70, 80) if malo and roto else (210, 206, 226), r=5)
        tp.circle(x, 348, 8, fill=(255, 70, 80) if malo and roto else (90, 220, 130))
    if roto:
        for j in range(5):
            q = j * 1.26 + t * 3
            tp.line([(275 + 26 * math.cos(q), 240 + 26 * math.sin(q)), (275 + 48 * math.cos(q), 240 + 48 * math.sin(q))], 5, (255, 220, 90))


SPEC = P.spec(
    158, "violeta", "blues", ['SE ROMPIÓ', 'LA CONSOLA Y', 'NACIÓ EL FUZZ'], 'Nashville', 'rompio', '¡SE ROMPIÓ!',
    fondos=[(None, 87), ('Nashville', 83), ('pedal', 88)],
    poses=[(None, 'señala'), ('rompio', 'susto'), ('Nashville', 'explica'), ('numero', 'festeja'), ('pedal', 'explica'), ('borrado', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Nashville', 'Dejaron', 'UN CANAL FALLADO', 'ENSUCIÓ EL SONIDO'), ('Dejaron', 'pedal', 'DEJARON LA TOMA', 'Y FUE N.º 1 COUNTRY'), ('pedal', 'borrado', 'DESPUÉS LLEGÓ', 'EL PEDAL DE FUZZ')],
    preg=('borrado', '¿La hubieras', 'borrado?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'r': 'rompio', 'f': 'canal fallado'})
