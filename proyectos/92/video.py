"""92 Humbucker = mata-zumbidos — fórmula soniko."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE, YEL, NAVY, PINK
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
TT = {}
GRIS = (30, 30, 34)
AMAR = (255, 200, 40)
TINTA = (25, 25, 30)

CFG = dict(num=92, nombre="Humbucker significa mata-zumbidos", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="¿Tu guitarra tiene humbuckers? El nombre lo dice todo: hum es zumbido y buck es cancelar. ¡Son dos "
                 "bobinas al revés que anulan el zumbido entre las dos! Lo inventó Seth Lover en Gibson, en los años "
                 "cincuenta. ¿Vos tenés simples o dobles?",
           sub=dict(comun.SUB, hi=AMAR, stroke_col=GRIS, shadow=GRIS))


def hb(tp, w, h, t, ki):
    for j, (y, col) in enumerate(((95, (40, 40, 44)), (195, (40, 40, 44)))):
        tp.rect(60, y - 40, w - 60, y + 40, fill=col, outline=AMAR, w=3, r=16)
        for k in range(6):
            tp.circle(110 + k * (w - 220) / 5, y, 11, fill=(200, 200, 200))
        a = t * 6 * (1 if j == 0 else -1)
        tp.arc(w - 30, y, 18, math.degrees(a), math.degrees(a) + 270, 5, AMAR)
    k = smooth(ramp(t, 0.4, 1.6))
    for j, s in enumerate((1, -1)):
        pts = [(60 + i * 12, 300 + j * 0 + s * 26 * math.sin(i * 0.7 + t * 6) * (1 - k)) for i in range(31)]
        tp.line(pts, 5, (255, 90, 90) if j == 0 else (120, 180, 255))
    tp.text(w / 2, h - 40, "RUIDO = 0" if k > 0.9 else "+  y  −", "arialblack", 40, AMAR)


SPEC = dict(
    num=92, acabado=True, musica="rock",
    tema=dict(barra=GRIS, num=AMAR, num_txt=GRIS, gancho_borde=GRIS, card=(26, 26, 30), borde=AMAR, tinta=WHITE,
              estilo="neon", acento=AMAR),
    gancho=[("HUMBUCKER", AMAR), ("SIGNIFICA", WHITE), ("¡MATA-ZUMBIDOS!", AMAR)],
    gancho_hasta="nombre",
    error="bobinas",
    sello=("¡SIN RUIDO!", AMAR),
    sello_sfx="boom",
    fondos=[(None, 44), ("bobinas", 10), ("Seth", 39)],
    poses=[(None, "señala"), ("bobinas", "susto"), ("anulan", "festeja"), ("Seth", "explica"), ("tenes", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(hb, "Seth", x=705, w=480, h=400, y=1050),
        tarjeta("nombre", "bobinas", "HUM = ZUMBIDO", "BUCK = CANCELAR", AMAR, s1=46, s2=44, w=600, h=180),
        tarjeta("Seth", "tenes", "SETH LOVER", "GIBSON, AÑOS 50", AMAR, s1=50, s2=42, w=560, h=180),
        pregunta_card("tenes", "¿Simples", "o dobles?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
