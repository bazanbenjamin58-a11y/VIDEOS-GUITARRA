// node herramientas/carruseles/historias.js SALIDA [parte de]   -> historia diaria "Acorde del día" (1080x1920) y SALIDA/historias.json
const fs = require('fs'), path = require('path'), { chromium } = require('playwright'), { acorde, lab, dedos, dataUri, PAL } = require('./piezas'), A = require('./acordes');
const RAIZ = path.join(__dirname, '..', '..'), fondo = n => dataUri(path.join(RAIZ, 'fondos', fs.readdirSync(path.join(RAIZ, 'fondos')).find(f => f.startsWith(`fondo_${n}_`))));
// nombre, cifra, puntos [cuerda, traste, dedo], arriba, consejo, fondo, paleta
const L = [
  ['Mi menor', 'Em', A.Mim.puntos, A.Mim.arriba, 'Dos dedos y suenan las seis cuerdas.', 88, 'azul'],
  ['La menor', 'Am', A.Lam.puntos, A.Lam.arriba, 'Es la forma de Mi, corrida una cuerda.', 107, 'oro'],
  ['Do', 'C', A.Do.puntos, A.Do.arriba, 'Arqueá el índice para que suene la 1ª.', 96, 'rojo'],
  ['Sol', 'G', A.Sol.puntos, A.Sol.arriba, 'Suenan las seis. Que ningún dedo tape a la de al lado.', 121, 'verde'],
  ['Re', 'D', A.Re.puntos, A.Re.arriba, 'Solo las cuatro cuerdas más finas.', 92, 'violeta'],
  ['Mi', 'E', A.Mi.puntos, A.Mi.arriba, 'Es Mi menor con el índice en la 3ª.', 86, 'rojo'],
  ['La', 'A', A.La.puntos, A.La.arriba, 'Tres dedos juntitos en el traste 2.', 83, 'turquesa'],
  ['Fa fácil', 'Fmaj7', A.FaF.puntos, A.FaF.arriba, 'Tu reemplazo del Fa mientras aprendés la cejilla.', 114, 'oro'],
  ['Re menor', 'Dm', [[1, 1, 1], [3, 2, 2], [2, 3, 3]], 'XXO...', 'Suena triste. Probalo justo después de Fa.', 105, 'violeta'],
  ['La séptima', 'A7', [[4, 2, 2], [2, 2, 3]], 'XO.O.O', 'Es el que pide ir a Re.', 130, 'oro'],
  ['Mi séptima', 'E7', [[3, 1, 1], [5, 2, 2]], 'O.O.OO', 'Es el que pide ir a La.', 161, 'rojo'],
  ['Re séptima', 'D7', [[2, 1, 1], [3, 2, 2], [1, 2, 3]], 'XXO...', 'Es el que pide ir a Sol.', 98, 'turquesa'],
  ['Sol séptima', 'G7', [[1, 1, 1], [5, 2, 2], [6, 3, 3]], '..OOO.', 'Es el que pide ir a Do.', 110, 'verde'],
  ['Si séptima', 'B7', [[4, 1, 1], [5, 2, 2], [3, 2, 3], [1, 2, 4]], 'X...O.', 'Usa los cuatro dedos y pide ir a Mi.', 99, 'violeta'],
  ['Do séptima', 'C7', [[2, 1, 1], [4, 2, 2], [5, 3, 3], [3, 3, 4]], 'X....O', 'Do con el meñique en la 3ª. Pide ir a Fa.', 102, 'rojo'],
  ['Mi menor séptima', 'Em7', [[5, 2, 2]], 'O.OOOO', 'Se hace con un solo dedo.', 126, 'azul'],
  ['La menor séptima', 'Am7', [[2, 1, 1], [4, 2, 2]], 'XO.O.O', 'Es La menor sin el anular. Más suave.', 160, 'violeta'],
  ['Do con novena', 'Cadd9', [[4, 2, 1], [5, 3, 2], [2, 3, 3]], 'X..O.O', 'Un Do más dulce, para baladas.', 156, 'azul'],
  ['La sus2', 'Asus2', [[4, 2, 1], [3, 2, 2]], 'XO..OO', 'Ni mayor ni menor: queda flotando.', 84, 'turquesa'],
  ['Re sus4', 'Dsus4', [[3, 2, 1], [2, 3, 3], [1, 3, 4]], 'XXO...', 'Queda en suspenso. Después tocá Re y descansa.', 89, 'violeta'],
  ['Re sus2', 'Dsus2', [[3, 2, 1], [2, 3, 3]], 'XXO..O', 'Es Re sin el dedo de la 1ª cuerda.', 133, 'verde'],
  ['Fa chiquito', 'F', [[3, 2, 2], [4, 3, 3]], 'XX....', 'El índice pisa dos cuerdas: un paso antes de la cejilla.', 120, 'rojo', [2, 1, 1, 1]],
];
(async () => {
  const [salida, parte = 0, de = 1] = process.argv.slice(2); fs.mkdirSync(salida, { recursive: true });
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  for (let i = +parte; i < L.length; i += +de) {
    const [n, cifra, puntos, arriba, consejo, f, pal, cejilla] = L[i], p = PAL[pal], D = [...new Set([...puntos.map(x => x[2]), ...(cejilla ? [cejilla[3]] : [])])].sort();
    await pg.setContent(`<!doctype html><meta charset="utf8"><style>*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;overflow:hidden;font-family:Inter,'Noto Color Emoji';color:${p.tinta};background:${p.osc}}
    .bg{position:absolute;width:1080px;height:1920px;object-fit:cover}.velo{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,5,20,.5),rgba(8,5,20,.08) 26%,rgba(8,5,20,.05) 66%,rgba(8,5,20,.6))}
    .lab{display:inline-block;white-space:nowrap;font-family:'DejaVu Sans';font-weight:700;text-transform:uppercase;letter-spacing:-1px;line-height:1.08;padding:12px 30px 14px;border:8px solid ${p.osc};border-radius:22px;background:#fff;color:${p.osc};box-shadow:0 10px 0 ${p.osc}}.lab.a{background:${p.ac}}
    .tit{position:absolute;top:236px;left:0;right:0;text-align:center}.fila{margin-bottom:-2px}
    .hoja{position:absolute;left:150px;right:150px;top:548px;background:${p.papel};border:8px solid ${p.osc};border-radius:50px;box-shadow:0 14px 0 ${p.osc},0 36px 60px rgba(0,0,0,.45);padding:30px 30px 34px;display:flex;flex-direction:column;align-items:center;gap:18px}
    .dedos{display:flex;gap:24px;justify-content:center;font-size:32px;font-weight:700}.dedos span{display:flex;align-items:center;gap:10px}.dedos i{width:46px;height:46px;border-radius:50%;color:#fff;font:900 27px Inter;display:flex;align-items:center;justify-content:center}
    .con{position:absolute;left:96px;right:96px;top:1420px;text-align:center;text-wrap:balance}.con span{display:inline-block;background:${p.ac2};color:#fff;border:7px solid #fff;outline:7px solid ${p.osc};border-radius:30px;font-size:44px;font-weight:800;line-height:1.18;padding:22px 36px;box-shadow:0 18px 34px rgba(0,0,0,.5)}
    .per{position:absolute;filter:drop-shadow(0 16px 18px rgba(0,0,0,.45))}.us{position:absolute;left:0;right:0;top:1612px;text-align:center;color:#fff;font-size:36px;font-weight:800;text-shadow:0 3px 10px rgba(0,0,0,.8)}</style>
    <img class="bg" src="${fondo(f)}"><div class="velo"></div><div class="tit">${lab('Acorde del día', 'b', -1.6, 62)}${lab(`${n} <span style="opacity:.6;text-transform:none">${cifra}</span>`, 'a', 1.2, n.length > 13 ? 66 : n.length > 9 ? 84 : 104)}</div>
    <div class="hoja">${acorde({ ancho: 600, trastes: 3, puntos, arriba, cejilla })}${dedos(D)}</div><div class="con"><span>${consejo}</span></div><div class="us">@mundoguitarrab</div>`);
    await pg.evaluate(async () => { await document.fonts.ready; const l = document.querySelector('.tit').lastElementChild.firstElementChild; let z = parseFloat(getComputedStyle(l).fontSize); while (l.offsetWidth > 940 && z > 40) l.style.fontSize = --z + 'px'; });
    const mal = await pg.evaluate(() => { const h = document.querySelector('.hoja').getBoundingClientRect(), c = document.querySelector('.con span').getBoundingClientRect(), t = document.querySelector('.tit').lastElementChild.getBoundingClientRect(), l = [...document.querySelectorAll('.lab')].map(e => e.getBoundingClientRect()); return [h.bottom > c.top + 6 && 'hoja tapa consejo ' + Math.round(h.bottom - c.top), t.bottom > h.top && 'título tapa hoja', l.some(r => r.left < 40) && 'título ancho', c.bottom > 1604 && 'consejo bajo'].filter(Boolean); });
    if (mal.length) console.log(cifra, mal.join(' | '));
    await pg.screenshot({ path: path.join(salida, `historia_${String(i + 1).padStart(2, '0')}.jpg`), type: 'jpeg', quality: 92 });
  }
  if (+parte === 0) fs.writeFileSync(path.join(salida, 'historias.json'), JSON.stringify(L.map((x, i) => ({ n: i + 1, titulo: x[0] + ' (' + x[1] + ')' })), null, 1));
  await b.close();
})();
