"""382 Cantar y tocar sin trabarte."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=382, nombre='Cantar y tocar sin trabarte', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 70),
           texto='¿Te trabás cuando querés cantar y tocar a la vez? Es normal: ¡son dos trabajos distintos! Primero, tocá el ritmo hasta que salga solo, mirando la tele. Después, tarareá arriba, sin letra. Recién al final sumá las palabras. ¡De a una capa, como una torta! ¿Qué canción querés cantar tocando?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "DE A UNA CAPA", AC)
    listo = not TT or t < TT["a"] - 0.25
    capas = (((160, 96, 60), "1  RITMO"), ((250, 176, 90), "2  TARAREO"), ((255, 226, 236), "3  LETRA"))
    tp.ellipse(76, 326, 404, 358, fill=(206, 214, 220), outline=TINTA, w=4)
    tp.rect(222, 344, 258, 358, fill=(206, 214, 220))
    for i, (c, s) in enumerate(capas):
        u = 1 if listo else max(0, min(1, (t - TT["abc"[i]] + 0.1) / 0.35))
        if u <= 0:
            continue
        a = 138 - i * 20
        y = 330 - i * 62 - 130 * (1 - smooth(u)) * (1 if i else 1)
        if y - 62 < 78:
            y = 140
        tp.rect(240 - a, y - 58, 240 + a, y, fill=c, outline=TINTA, w=5, r=10)
        for k in range(int(a * 2 // 24)):
            tp.circle(240 - a + 14 + k * 24, y - 55, 8, fill=(255, 250, 244))
        tp.text(240, y - 25, s, "arialblack", 28, TINTA if i else WHITE)
    if listo or t > TT["c"] + 0.3:
        y = 330 - 3 * 62 + 4
        for d in (-34, 0, 34):
            tp.rect(240 + d - 5, y - 30, 240 + d + 5, y, fill=((226, 60, 80), (70, 140, 220), (90, 180, 90))[(d + 34) // 34], outline=TINTA, w=2)
            h = 13 + 3 * math.sin(t * 14 + d)
            tp.poly(P.suave([(240 + d, y - 32 - h), (240 + d + 6, y - 36), (240 + d, y - 29), (240 + d - 6, y - 36)]), fill=(255, 190, 50))
        P.notas(tp, t, 60, 108, 240, 110, 2, AC, 0.8)
        P.notas(tp, t + 0.7, 380, 430, 240, 110, 2, AC, 0.8)


SPEC = P.spec(
    382, "verde", "pop", ['¿TE TRABÁS AL', 'CANTAR Y TOCAR', 'A LA VEZ?'], 'Es normal', 'trabas', '¡UY!',
    fondos=[(None, 93), ('Primero', 120), ('Recien', 91)],
    poses=[(None, 'señala'), ('trabas', 'susto'), ('Es normal', 'explica'), ('Primero', 'explica'), ('De a una', 'festeja'), ('Que cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Es normal', 'Despues', '1. EL RITMO,', 'SIN PENSAR'), ('Despues', 'Recien', '2. TARAREÁ,', 'SIN LETRA'), ('Recien', 'Que cancion', '3. SUMÁ LAS', 'PALABRAS')],
    preg=('Que cancion', '¿Qué canción', 'querés cantar?'),
    lado='der', transicion='circulo', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'Primero', 'b': 'Despues', 'c': 'Recien'})
