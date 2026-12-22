"""126 Santo Santo Santo en guitarra — John B. Dykes, 1861 (dominio público)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mastil_video import hacer

CANCION = dict(
    num=126,
    titulo='SANTO, SANTO, SANTO',
    bajada='VERSIÓN POP',
    cierre='GUARDALO Y PRACTICALO',
    bpm=116,
    estilo='pop',
    compas=4,
    cuerpo=(70, 140, 190),
    luces=((30, 90, 140), (80, 50, 140)),
    notas='C3:1 C3:1 E3:1 E3:1 G3:2 G3:2 A3:2 A3:1 A3:1 G3:2 E3:2 G3:1.5 G3:.5 G3:1 G3:1 C4:2 B3:1 G3:1 D3:1 G3:1 A3:1.5 G3:.5 G3:4 C3:1 C3:1 E3:1 E3:1 G3:2 G3:2 A3:1.5 A3:.5 A3:1 A3:1 G3:2 E3:2 C4:2 G3:1 G3:1 A3:2 E3:2 F3:1 D3:1 D3:1.5 C3:.5 C3:4',
    acordes='DO:2 LA_m:2 SOL:2 DO:2 FA:4 DO:4 SOL:4 DO:2 SOL:2 RE7:4 SOL:4 DO:2 LA_m:2 SOL:2 DO:2 FA:4 DO:4 DO:4 FA:2 DO:2 SOL7:4 DO:4')
if __name__ == "__main__":
    hacer(CANCION, sys.argv[1] if len(sys.argv) > 1 else "listos/126 Santo Santo Santo en guitarra.mp4")
