// PERSONAJES=carpeta node herramientas/carruseles/historias2.js SALIDA PRIMER_DIA [parte de]
// Historias desde el 31-12-2026 (el usuario pidió acordes más lindos y nombrar marcas): por día, un acorde (9:47) y una de marca o "vos elegís" (18:47).
const fs = require('fs'), path = require('path'), { chromium } = require('playwright'), { acorde, lab, dedos, dataUri, PAL } = require('./piezas');
const RAIZ = path.join(__dirname, '..', '..'), fondo = n => dataUri(path.join(RAIZ, 'fondos', fs.readdirSync(path.join(RAIZ, 'fondos')).find(f => f.startsWith(`fondo_${n}_`))));
// gancho, nombre, cifra, puntos [cuerda, traste, dedo], arriba, consejo, fondo, paleta, notas esperadas, primer traste, trastes
const A = [
  ['Dos dedos y pura magia', 'Mi menor 9', 'Em9', [[5, 2, 2], [1, 2, 3]], 'O.OOO.', 'Arpegialo lento, de la 6ª a la 1ª.', 88, 'azul', 'E B D G B F#'],
  ['Brindá con este', 'Do maj9', 'Cmaj9', [[5, 3, 3]], 'X.OOOO', 'Un solo dedo. Probalo en lugar de un Do.', 107, 'oro', 'C D G B E'],
  ['Si menor SIN cejilla', 'Si menor 7', 'Bm7', [[5, 2, 1], [3, 2, 2], [1, 2, 3]], 'X.O.O.', 'Tu escape cuando una canción pide Bm.', 96, 'rojo', 'B D A B F#'],
  ['Suena a atardecer', 'Re maj7', 'Dmaj7', [[3, 2, 1], [2, 2, 2], [1, 2, 3]], 'XXO...', 'Después tocá Sol maj7 y quedate ahí.', 92, 'violeta', 'D A C# F#'],
  ['El acorde de Hendrix', 'Mi 7#9', 'E7#9', [[5, 7, 2], [4, 6, 1], [3, 7, 3], [2, 8, 4]], 'O....X', 'Es el de Purple Haze. Tocalo con ganas.', 161, 'rojo', 'E E G# D G', 6],
  ['Atardecer, parte 2', 'Sol maj7', 'Gmaj7', [[6, 3, 3], [5, 2, 2], [1, 2, 1]], '..OOO.', 'Alternalo con Re maj7: ya tenés una canción.', 121, 'verde', 'G B D G B F#'],
  ['Parece de película', 'Mi menor add9', 'Em(add9)', [[5, 2, 1], [4, 4, 3]], 'O..OOO', 'Estirá el anular hasta el traste 4. Vale la pena.', 126, 'azul', 'E B F# G B E', 1, 4],
  ['Queda flotando', 'Fa maj7#11', 'Fmaj7#11', [[4, 3, 3], [3, 2, 2]], 'XX..OO', 'Dos dedos. Después de Mi menor suena soñado.', 114, 'turquesa', 'F A B E'],
  ['Más dulce que un La', 'La maj7', 'Amaj7', [[4, 2, 2], [3, 1, 1], [2, 2, 3]], 'XO...O', 'Ideal para cerrar una balada.', 83, 'oro', 'A E G# C# E'],
  ['Enorme y brillante', 'Fa# 7 add11', 'F#7(add11)', [[6, 2, 1], [5, 4, 3], [4, 4, 4], [3, 3, 2]], '....OO', 'Es la forma de Mi corrida dos trastes.', 130, 'violeta', 'F# C# F# A# B E', 1, 4],
  ['Otro sin cejilla', 'Do# menor 7', 'C#m7', [[5, 4, 1], [4, 6, 3], [3, 6, 4]], 'X...OO', 'Las dos más finas al aire hacen la magia.', 105, 'azul', 'C# G# C# B E', 4],
  ['Un Re con más aire', 'Re add9 / Fa#', 'Dadd9/F#', [[6, 2, 1], [3, 2, 2], [2, 3, 3]], '.OO..O', 'Une Sol con Mi menor como en las baladas.', 98, 'verde', 'F# A D A D E'],
  ['Triste, pero hermoso', 'La menor add9', 'Am(add9)', [[2, 1, 1], [4, 2, 2], [3, 4, 4]], 'XO...O', 'Estirá el meñique hasta el traste 4.', 160, 'violeta', 'A E B C E', 1, 4],
  ['Te deja en suspenso', 'La 7 sus4', 'A7sus4', [[4, 2, 2], [2, 3, 3]], 'XO.O.O', 'Dos dedos. Después bajá a La y descansá.', 84, 'turquesa', 'A E G D E'],
  ['El más tierno', 'Do maj7', 'Cmaj7', [[4, 2, 2], [5, 3, 3]], 'X..OOO', 'Es Do sin el índice. Probalo con La menor.', 156, 'rojo', 'C E G B E'],
];
// etiqueta, título, texto, pregunta, pose, fondo, paleta, título para la lista, cuenta para etiquetar
const B = [
  ['Vos elegís', 'Stratocaster o Les Paul', ['Fender Stratocaster', 'Gibson Les Paul'], 'Respondé esta historia con la tuya', 'piensa', 98, 'rojo'],
  ['Dato de marca', 'Leo Fender', 'El hombre detrás de la Telecaster y la Stratocaster <b>no sabía tocar la guitarra</b>.', '¿Lo sabías?', 'explica', 161, 'oro', 'fender'],
  ['Vos elegís', '¿Púa o dedos?', ['Púa', 'Dedos'], 'Contame cómo tocás', 'toca', 99, 'verde'],
  ['Dato de marca', 'BOSS DS-1', 'Este pedal de distorsión salió en <b>1978</b> y se sigue fabricando hoy.', '¿Lo tuviste alguna vez?', 'electrica', 102, 'azul'],
  ['Adiviná', '¿Qué acorde es?', { puntos: [[3, 2, 1], [1, 2, 2], [2, 3, 3]], arriba: 'XXO...', r: 'Re mayor (D)' }, 'Respondé sin mirar abajo', 'senala', 133, 'violeta'],
  ['Dato de marca', 'Ernie Ball', 'A sus alumnos les costaba la 3ª cuerda por lo dura que era. Así empezaron las <b>Slinky</b>, más finas, en 1962.', '¿Qué calibre usás?', 'arriba', 89, 'violeta'],
  ['Vos elegís', 'Tu primera guitarra', ['Criolla', 'Eléctrica', 'Acústica'], '¿Con cuál empezaste?', 'saluda', 120, 'turquesa'],
  ['Dato de marca', 'Gretsch', 'Empezó en Brooklyn en <b>1883</b> haciendo banjos, tambores y panderetas.', '¿Te gusta cómo suenan?', 'explica', 86, 'oro'],
  ['Vos elegís', '¿Qué te cuesta más?', ['La cejilla', 'El ritmo', 'Cantar y tocar'], 'Respondé esta historia', 'piensa', 107, 'azul'],
  ['Dato de marca', 'Martin', 'Fabrica guitarras desde <b>1833</b>. ¡Es más vieja que el teléfono!', '¿Acústica o criolla?', 'toca', 92, 'verde'],
  ['Adiviná', '¿Qué acorde es?', { puntos: [[2, 1, 1], [4, 2, 2], [3, 2, 3]], arriba: 'XO...O', r: 'La menor (Am)' }, 'Respondé sin mirar abajo', 'senala', 84, 'rojo'],
  ['Dato de marca', 'Epiphone', 'Fue rival de Gibson durante años. En <b>1957</b>, Gibson la compró.', '¿Tenés una Epiphone?', 'electrica', 96, 'rojo'],
  ['Vos elegís', 'Una para toda la vida', ['Fender', 'Gibson', 'Ibanez', 'Yamaha'], '¿Con cuál te quedás?', 'arriba', 130, 'oro'],
  ['Dato de marca', 'Rickenbacker', 'El primer acorde de A Hard Day\'s Night, de los Beatles, tiene la <b>Rickenbacker de 12 cuerdas</b> de George Harrison.', '¿Lo reconocés al toque?', 'festeja', 91, 'violeta'],
  ['Vos elegís', '¿Cuánto hace que tocás?', ['Recién arranco', 'De 1 a 5 años', 'Más de 5 años'], 'Respondé, quiero saber', 'saluda', 126, 'turquesa'],
];
// control: las notas que suenan tienen que ser las del acorde
const N = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'], AIRE = [4, 9, 2, 7, 11, 4];
for (const [, , cifra, pts, arr, , , , esp] of A) {
  const s = [...arr].map((m, i) => m === 'X' ? 0 : N[(AIRE[i] + (m === 'O' ? 0 : pts.find(p => p[0] === 6 - i)[1])) % 12]).filter(Boolean).join(' ');
  if (s !== esp) throw new Error(`${cifra}: suena ${s} y no ${esp}`);
}
const css = p => `*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;overflow:hidden;font-family:Inter,'Noto Color Emoji';color:${p.tinta};background:${p.osc}}
.bg{position:absolute;width:1080px;height:1920px;object-fit:cover}.velo{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,5,20,.5),rgba(8,5,20,.08) 26%,rgba(8,5,20,.05) 66%,rgba(8,5,20,.6))}
.lab{display:inline-block;white-space:nowrap;font-family:'DejaVu Sans';font-weight:700;letter-spacing:-1px;line-height:1.08;padding:12px 30px 14px;border:8px solid ${p.osc};border-radius:22px;background:#fff;color:${p.osc};box-shadow:0 10px 0 ${p.osc}}.lab.a{background:${p.ac}}
.tit{position:absolute;top:236px;left:0;right:0;text-align:center}.fila{margin-bottom:-2px}
.hoja{position:absolute;left:150px;right:150px;top:548px;background:${p.papel};border:8px solid ${p.osc};border-radius:50px;box-shadow:0 14px 0 ${p.osc},0 36px 60px rgba(0,0,0,.45);padding:30px 30px 34px;display:flex;flex-direction:column;align-items:center;gap:18px}
.hoja.t{left:100px;right:100px;padding:52px 48px;font-size:56px;font-weight:700;line-height:1.28;text-align:center;text-wrap:balance}.hoja.t b{color:${p.ac2}}
.op{width:100%;background:${p.osc};color:#fff;border-radius:26px;padding:24px;font-size:54px;font-weight:800;text-align:center}.op:nth-child(even){background:${p.ac2}}
.dedos{display:flex;gap:24px;justify-content:center;font-size:32px;font-weight:700}.dedos span{display:flex;align-items:center;gap:10px}.dedos i{width:46px;height:46px;border-radius:50%;color:#fff;font:900 27px Inter;display:flex;align-items:center;justify-content:center}
.con{position:absolute;left:96px;right:96px;top:1420px;text-align:center;text-wrap:balance}.con span{display:inline-block;background:${p.ac2};color:#fff;border:7px solid #fff;outline:7px solid ${p.osc};border-radius:30px;font-size:44px;font-weight:800;line-height:1.18;padding:22px 36px;box-shadow:0 18px 34px rgba(0,0,0,.5)}
.per{position:absolute;left:50%;transform:translateX(-50%);bottom:0;filter:drop-shadow(0 16px 18px rgba(0,0,0,.45))}.us{position:absolute;left:0;right:0;top:1612px;text-align:center;color:#fff;font-size:36px;font-weight:800;text-shadow:0 3px 10px rgba(0,0,0,.8)}
.res{position:absolute;left:0;right:0;top:1690px;text-align:center;color:#fff;font-size:38px;font-weight:700;transform:rotate(180deg);text-shadow:0 3px 10px rgba(0,0,0,.9)}`;
(async () => {
  const [salida, dia0, parte = 0, de = 1] = process.argv.slice(2); fs.mkdirSync(salida, { recursive: true });
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const T = A.flatMap((a, i) => [['a', a, i], ['b', B[i], i]]), id = k => `historia_${23 + k}`;
  for (let k = +parte; k < T.length; k += +de) {
    const [t, x] = T[k]; let cuerpo, p, fo;
    if (t === 'a') {
      const [g, n, cifra, puntos, arriba, consejo, f, pal, , primero = 1, trastes = 3] = x; p = PAL[pal]; fo = f;
      cuerpo = `<div class="tit">${lab(g, 'b', -1.6, 62)}${lab(`${n} <span style="opacity:.6">${cifra}</span>`, 'a', 1.2, 92)}</div><div class="hoja">${acorde({ ancho: trastes === 4 ? 510 : 600, trastes, primero, puntos, arriba })}${dedos([...new Set(puntos.map(q => q[2]))].sort())}</div><div class="con"><span>${consejo}</span></div><div class="us">@mundoguitarrab</div>`;
    } else {
      const [g, n, c, q, pose, f, pal] = x; p = PAL[pal]; fo = f;
      const hoja = Array.isArray(c) ? `<div class="hoja" style="left:130px;right:130px;padding:36px">${c.map(o => `<div class="op">${o}</div>`).join('')}</div>` : c.puntos ? `<div class="hoja">${acorde({ ancho: 600, trastes: 3, ...c })}</div>` : `<div class="hoja t"><p>${c}</p></div>`;
      cuerpo = `<div class="tit">${lab(g, 'b', -1.6, 62)}${lab(n, 'a', 1.2, 92)}</div>${c.puntos ? '' : `<img class="per" src="${dataUri(path.join(process.env.PERSONAJES, pose + '.png'))}">`}${hoja}<div class="con" id="q"><span>${q}</span></div>${c.puntos ? `<div class="us">@mundoguitarrab</div><div class="res">${c.r}</div>` : ''}`;
    }
    await pg.setContent(`<!doctype html><meta charset="utf8"><style>${css(p)}</style><img class="bg" src="${fondo(fo)}"><div class="velo"></div>${cuerpo}`);
    const mal = await pg.evaluate(async () => {
      await document.fonts.ready; const R = e => e.getBoundingClientRect();
      for (const l of document.querySelectorAll('.lab')) { let z = parseFloat(getComputedStyle(l).fontSize); while (l.offsetWidth > 940 && z > 40) l.style.fontSize = --z + 'px'; }
      const h = document.querySelector('.hoja'), q = document.querySelector('.con'), im = document.querySelector('.per');
      if (im) { q.style.top = R(h).bottom + 46 + 'px'; await im.decode(); const y = R(q).bottom + 24; im.style.height = Math.min(1700 - y + 220, 760) + 'px'; im.style.bottom = 'auto'; im.style.top = y + 'px'; }
      return [R(h).bottom > R(q).top + 6 && 'hoja tapa', R(document.querySelector('.tit')).bottom > R(h).top + 4 && 'título tapa', R(q).bottom > 1604 && 'consejo bajo', im && R(im).height < 380 && 'personaje chico'].filter(Boolean);
    });
    if (mal.length) console.log(id(k), x[1], mal.join(' | '));
    await pg.screenshot({ path: path.join(salida, id(k) + '.jpg'), type: 'jpeg', quality: 92 });
  }
  if (+parte === 0) fs.writeFileSync(path.join(salida, 'historias2.json'), JSON.stringify(T.map(([t, x, i], k) => ({ id: id(k), dia: new Date(+new Date(dia0 + 'T12:00:00Z') + i * 864e5).toISOString().slice(0, 10), hora: t === 'a' ? 9 : 18, titulo: t === 'a' ? `${x[1]} (${x[2]})` : `${x[0]}: ${x[1]}`, ...(t === 'b' && x[7] ? { etiqueta: x[7] } : {}) })), null, 1));
  await b.close();
})();
