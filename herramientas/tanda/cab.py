import os,json,sys
import re
V={}
def _w(ruta, texto):
    """escribe solo si cambió y de un solo golpe: los renders pueden estar leyendo el archivo"""
    if os.path.exists(ruta) and open(ruta).read() == texto: return
    open(ruta+".n","w").write(texto); os.replace(ruta+".n", ruta)
def v(num,nombre,pal,mus,texto,g,hasta,err,sello,fondos,poses,tarj,preg,lado,tr,amb,dib,size=68,sfx=None,tit=None,alts=(),desc="",q="",tags="",tt=None):
    V[num]=dict(tit=tit,desc=desc,q=q,tags=tags,nombre=nombre)
    os.makedirs(f"proyectos/{num}",exist_ok=True)
    extra=f", sfx={sfx!r}" if sfx else ""
    _w(f"proyectos/{num}/video.py",f'''"""{num} {nombre}."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {{}}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["{pal}"]

CFG = dict(num={num}, nombre={nombre!r}, voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("{pal}", {size}),
           texto={texto!r})


def dibujo(tp, w, h, t, ki):
{dib.strip(chr(10))}


SPEC = P.spec(
    {num}, "{pal}", "{mus}", {g!r}, {hasta!r}, {err!r}, {sello!r},
    fondos={fondos!r},
    poses={poses!r},
    dibujo=dibujo,
    tarjetas={tarj!r},
    preg={preg!r},
    lado={lado!r}, transicion={tr!r}, ambiente={amb!r}{extra})
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={tt or {}!r})
''')
    _w(f"listos/{num} {nombre}.txt",f"TÍTULO: {tit}\nAlternativas:\n- {alts[0]}\n- {alts[1]}\n\nDESCRIPCIÓN:\n{desc}\n\n{q} 👇\n\nSeguí @mundoguitarrab y aprendé algo nuevo de guitarra todos los días 🎸\n\n{tags}\n\nMúsica y efectos: generados por el motor del video (sin licencia de terceros).\n")


