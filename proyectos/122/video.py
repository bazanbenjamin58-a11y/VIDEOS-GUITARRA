"""122 Sublime Gracia en guitarra — melodía tradicional "New Britain" (1829, dominio público)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mastil_video import hacer

CANCION = dict(
    num=122,
    titulo='SUBLIME GRACIA',
    bajada='SOLO USÁS 2 TRASTES',
    cierre='GUARDALO Y PRACTICALO',
    bpm=92,
    estilo='balada',
    compas=3,
    anacrusa=1,
    notas='D3:1 G3:2 B3:.5 G3:.5 B3:2 A3:1 G3:2 E3:1 D3:2 D3:1 G3:2 B3:.5 G3:.5 B3:2 A3:1 D4:5 B3:1 D4:1.5 B3:.5 D4:.5 B3:.5 G3:2 D3:1 E3:1.5 G3:.5 G3:.5 E3:.5 D3:2 D3:1 G3:2 B3:.5 G3:.5 B3:2 A3:1 G3:3',
    acordes='SOL:7 DO:3 SOL:6 MI_m:3 RE:6 SOL:6 DO:3 SOL:3 MI_m:3 SOL:2 RE:1 SOL:3')
if __name__ == "__main__":
    hacer(CANCION, sys.argv[1] if len(sys.argv) > 1 else "listos/122 Sublime Gracia en guitarra.mp4")
