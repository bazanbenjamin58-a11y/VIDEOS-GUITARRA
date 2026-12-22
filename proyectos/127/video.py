"""127 Oh qué amigo nos es Cristo en guitarra — Charles C. Converse, 1868 (dominio público)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mastil_video import hacer

CANCION = dict(
    num=127,
    titulo='OH, QUÉ AMIGO',
    bajada='BALADA PARA EMPEZAR',
    cierre='GUARDALO Y PRACTICALO',
    bpm=78,
    estilo='balada',
    compas=4,
    cuerpo=(120, 176, 140),
    luces=((30, 100, 80), (40, 60, 130)),
    notas='D4:1.5 D4:.5 E4:.5 D4:.5 B3:.5 G3:.5 G3:2 E3:2 D3:1.5 G3:.5 B3:.5 G3:.5 D4:.5 B3:.5 A3:4 D4:1.5 D4:.5 E4:.5 D4:.5 B3:.5 G3:.5 G3:2 E3:2 D3:1.5 G3:.5 B3:.5 A3:.5 G3:.5 F#3:.5 G3:4',
    acordes='SOL:4 DO:4 SOL:4 RE:4 SOL:4 DO:4 SOL:2 RE:2 SOL:4')
if __name__ == "__main__":
    hacer(CANCION, sys.argv[1] if len(sys.argv) > 1 else "listos/127 Oh qué amigo nos es Cristo en guitarra.mp4")
