"""318 El autotune salió del petróleo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=318, nombre='El autotune salió del petróleo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 59),
           texto='¡El autotune lo inventó un ingeniero que buscaba petróleo! Andy Hildebrand usaba ondas de sonido para ver debajo de la tierra. En una comida, una mujer le pidió en broma una máquina para cantar afinada. ¡Y se dio cuenta de que la matemática era casi la misma! ¿Autotune sí, o no?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "DEL PETRÓLEO AL POP", AC)
    for y0, y1, c in ((232, 270, (196, 150, 96)), (270, 306, (166, 116, 70)), (306, 338, (126, 84, 52)), (338, 364, (92, 60, 42))):
        tp.rect(24, y0, 456, y1, fill=c)
    tp.ellipse(56, 318, 236, 358, fill=(24, 22, 28))
    tp.rect(24, 226, 456, 236, fill=(110, 176, 80))
    a = 0.24 * math.sin(t * 2.6)
    px, py = 142, 138
    tp.poly([(118, 228), (138, 140), (146, 140), (166, 228)], fill=(90, 100, 116), outline=TINTA, w=4)

    def g(dx, dy):
        return (px + dx * math.cos(a) - dy * math.sin(a), py + dx * math.sin(a) + dy * math.cos(a))
    tp.poly([g(-66, -8), g(58, -8), g(58, 8), g(-66, 8)], fill=(214, 60, 50), outline=TINTA, w=4)
    tp.poly([g(-94, -24), g(-64, -20), g(-64, 20), g(-92, 26), g(-84, 0)], fill=(214, 60, 50), outline=TINTA, w=4)
    tp.poly([g(48, 0), g(82, -6), g(82, 30), g(48, 26)], fill=(90, 100, 116), outline=TINTA, w=4)
    hx, hy = g(-90, 22)
    tp.line([(hx, hy), (54, 236)], 5, TINTA)
    tp.line([(54, 236), (92, 330)], 7, (150, 156, 170))
    for j in range(4):
        u = (t * 0.7 + j / 4) % 1
        r = 14 + 96 * u
        tp.line([(330 + r * math.cos(q), 238 + r * math.sin(q)) for q in [math.radians(d) for d in range(24, 157, 11)]], 5, P.lerp3((255, 236, 160), (126, 84, 52), u))
    k = P.paso(t, TT, "x", dur=0.7)
    pts = [(250 + i * 5, 150 + (1 - k) * (20 * math.sin(i * 0.5 + t * 6) + 12 * math.sin(i * 1.23 - t * 4)) + k * 24 * (1 if (i // 8) % 2 else -1)) for i in range(41)]
    tp.line(pts, 8, P.lerp3((226, 80, 60), AC, k))
    tp.text(350, 206, "AFINADO" if k > 0.6 else "DESAFINADO", "arialblack", 22, TINTA)


SPEC = P.spec(
    318, "verde", "pop", ['EL AUTOTUNE', 'SALIÓ DE BUSCAR', 'PETRÓLEO'], 'Andy', 'petroleo', '¡PETRÓLEO!',
    fondos=[(None, 130), ('En una', 102), ('se dio', 87)],
    poses=[(None, 'señala'), ('petroleo', 'susto'), ('Andy', 'explica'), ('En una', 'explica'), ('se dio', 'festeja'), ('Autotune si', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Andy', 'En una', 'SONIDO PARA VER', 'BAJO LA TIERRA'), ('En una', 'se dio', 'UN CHISTE', 'EN UNA COMIDA'), ('se dio', 'Autotune si', '1997: NACE', 'EL AUTO-TUNE')],
    preg=('Autotune si', '¿Autotune', 'sí, o no?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'afinada'})
