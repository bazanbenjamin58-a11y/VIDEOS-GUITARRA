"""530 El nombre que escondía a su mamá."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=530, nombre='El nombre que escondía a su mamá', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 66),
           texto='¡Se cambió el nombre para que su mamá no se enterara! Eunice Waymon quería ser pianista clásica. En mil novecientos cincuenta y cuatro consiguió trabajo en un bar, y para su mamá, que era pastora, eso era música del diablo. Así nació Nina Simone: el apellido, por una actriz francesa. ¿Cuál sería tu nombre artístico?')


def dibujo(tp, w, h, t, ki):
    c = P.paso(t, TT, "x", dur=0.5)
    B = (8, 14, 28)
    P.tit(tp, w, "NINA SIMONE" if c > 0.5 else "EUNICE WAYMON", COLOR, m=40)
    tp.rect(34, 82, 446, 360, fill=(30, 38, 66))
    for f in range(7):
        for i in range(9):
            x = 34 + i * 48 - (24 if f % 2 else 0)
            tp.rect(max(36, x + 2), 86 + f * 26, min(444, x + 45), 108 + f * 26, fill=(38, 48, 80))
    tp.rect(34, 318, 446, 360, fill=(86, 54, 46))
    # cartel del bar
    if c > 0.5:
        par = 1 if (t * 7) % 9 > 0.6 else 0.35
        a_ = P.lerp3((60, 50, 80), (255, 110, 190), par)
        tp.rect(44, 90, 220, 140, fill=(20, 24, 44), outline=a_, w=6, r=14)
        tp.text(132, 115, "NINA", "arialblack", 36, P.lerp3((70, 60, 90), (255, 200, 230), par))
    else:
        g = P.giro(130, 114, 1, 1.4 * math.sin(t * 2))
        tp.poly([g(-88, -26), g(88, -26), g(88, 26), g(-88, 26)], fill=(250, 236, 200), outline=B, w=5)
        tp.text(*g(0, -11), "HOY AL PIANO:", "arialblack", 15, (90, 60, 50))
        tp.text(*g(0, 11), "¿QUIÉN?", "arialblack", 20, (190, 50, 60))
    # la ventana con la mamá
    tp.rect(332, 100, 432, 206, fill=(90, 120, 180), outline=B, w=5)
    m_ = 0 if c > 0.5 else 1
    y = 176 + (1 - m_) * 60
    if m_:
        q = 3 * math.sin(t * 2.2)
        tp.poly(P.suave([(352 + q, 204), (360 + q, y + 14), (382 + q, y + 6), (404 + q, y + 14), (412 + q, 204)]), fill=(60, 60, 78))
        tp.circle(382 + q, y - 12, 23, fill=(116, 74, 50), outline=B, w=3)
        tp.poly(P.suave([(356 + q, y - 20), (362 + q, y - 40), (382 + q, y - 46), (402 + q, y - 40), (408 + q, y - 20), (382 + q, y - 28)]), fill=(70, 80, 130), outline=B, w=3)
        for d in (-1, 1):
            tp.circle(382 + q + d * 9, y - 13, 3, fill=WHITE)
            tp.line([(382 + q + d * 4, y - 20), (382 + q + d * 15, y - 23)], 3, B)
        tp.line([(376 + q, y), (388 + q, y)], 3, B)
    else:
        for i in range(5):
            tp.circle(346 + (i * 37) % 76, 112 + (i * 29) % 60, 2.4, fill=WHITE)
        tp.circle(402, 130, 13, fill=(250, 240, 200))
    tp.line([(382, 100), (382, 206)], 4, B)
    tp.line([(332, 153), (432, 153)], 4, B)
    tp.rect(324, 204, 440, 216, fill=(120, 80, 60), outline=B, w=3)
    # piano vertical y pianista de perfil
    tp.rect(262, 214, 392, 330, fill=(120, 66, 46), outline=B, w=5, r=4)
    tp.rect(254, 206, 400, 220, fill=(150, 86, 58), outline=B, w=4)
    tp.rect(232, 262, 300, 278, fill=(150, 86, 58), outline=B, w=4)
    for i in range(8):
        on = int(t * 7) % 8 == (i * 3) % 8
        tp.rect(234 + i * 8, 255, 241 + i * 8, 264, fill=(255, 200, 90) if on else WHITE, outline=B, w=1)
    tp.rect(238, 278, 248, 330, fill=(120, 66, 46), outline=B, w=3)
    tp.rect(136, 292, 204, 304, fill=(170, 50, 70), outline=B, w=4, r=4)
    for x in (146, 188):
        tp.rect(x, 304, x + 7, 334, fill=(60, 44, 40))
    s = 2.4 * math.sin(t * 3)
    tp.poly(P.suave([(144, 296), (142, 236), (156, 204 + s), (184, 202 + s), (196, 232), (204, 268), (250, 276), (262, 330), (214, 332), (196, 304)]), fill=(200, 60, 90) if c <= 0.5 else (250, 190, 70), outline=B, w=5)
    for q in range(2):
        a = 6 * math.sin(t * 8 + q * 2)
        tp.line([(174, 224 + s), (206, 250), (246 + a, 250)], 17, B)
        tp.line([(174, 224 + s), (206, 250), (245 + a, 250)], 10, (124, 80, 54))
    tp.circle(178, 176 + s, 26, fill=(124, 80, 54), outline=B, w=4)
    tp.poly(P.suave([(152, 184 + s), (146, 156 + s), (160, 130 + s), (186, 124 + s), (204, 146 + s), (200, 160 + s), (182, 156 + s), (168, 170 + s), (162, 190 + s)]), fill=(24, 20, 28), outline=B, w=3)
    tp.circle(192, 174 + s, 3, fill=B)
    tp.circle(170, 184 + s, 5, fill=COLOR)
    tp.arc(192, 184 + s, 7, 10, 110, 3, (190, 50, 70))
    P.notas(tp, t, 280, 316, 196, 96, 3, COLOR, 0.8)
    # copas del bar
    for x in (64, 104):
        tp.line([(x, 338), (x, 316)], 4, (200, 220, 236))
        tp.poly([(x - 13, 292), (x + 13, 292), (x, 317)], fill=(180, 90, 130) if x == 64 else (240, 190, 90), outline=(200, 220, 236), w=3)
    tp.rect(44, 338, 126, 346, fill=(150, 96, 66), outline=B, w=3)


SPEC = P.spec(
    530, "cian", "blues", ['SE CAMBIÓ', 'EL NOMBRE POR', 'SU MAMÁ'], 'Eunice', 'nombre', '¡QUE NO SE ENTERE!',
    fondos=[(None, 90), ('trabajo', 161), ('Nina', 86)],
    poses=[(None, 'señala'), ('nombre', 'susto'), ('Eunice', 'explica'), ('trabajo', 'explica'), ('Nina', 'festeja'), ('artistico', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Eunice', 'trabajo', 'EUNICE WAYMON,', 'PIANISTA CLÁSICA'), ('trabajo', 'Asi nacio', '1954: UN BAR EN', 'ATLANTIC CITY'), ('Asi nacio', 'artistico', 'NACE', 'NINA SIMONE')],
    preg=('artistico', '¿Tu nombre', 'artístico?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Nina Simone'})
