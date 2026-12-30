// PERSONAJES=carpeta node herramientas/carruseles/cuaderno.js SALIDA → páginas en jpg (BOCETO: 4 páginas)
const fs = require('fs'), path = require('path'), { chromium } = require('playwright'), { acorde, rasgueo, dedos, dataUri, PAL } = require('./piezas');
const F = path.join(__dirname, '..', '..', 'fondos'), fondo = n => dataUri(path.join(F, fs.readdirSync(F).find(f => f.startsWith(`fondo_${n}_`))));
const per = (n, st) => `<img class="per" style="${st}" src="${dataUri(path.join(process.env.PERSONAJES, n + '.png'))}">`;
const lab = (t, tam, giro = 0, c = '') => `<div class="fila"><span class="lab ${c}" style="font-size:${tam}px;transform:rotate(${giro}deg)">${t}</span></div>`;
const A = { // puntos [cuerda, traste, dedo], arriba de la 6ª a la 1ª, notas que tienen que sonar
  Do: ['C', [[5, 3, 3], [4, 2, 2], [2, 1, 1]], 'X..O.O', 'C E G C E'], Re: ['D', [[3, 2, 1], [1, 2, 2], [2, 3, 3]], 'XXO...', 'D A D F#'],
  Mi: ['E', [[3, 1, 1], [5, 2, 2], [4, 2, 3]], 'O...OO', 'E B E G# B E'], Sol: ['G', [[5, 2, 1], [6, 3, 2], [1, 3, 3]], '..OOO.', 'G B D G B G'],
  La: ['A', [[4, 2, 1], [3, 2, 2], [2, 2, 3]], 'XO...O', 'A E A C# E'], 'Mi menor': ['Em', [[5, 2, 2], [4, 2, 3]], 'O..OOO', 'E B E G B E'],
  'La menor': ['Am', [[2, 1, 1], [4, 2, 2], [3, 2, 3]], 'XO...O', 'A E A C E'], 'Re menor': ['Dm', [[1, 1, 1], [3, 2, 2], [2, 3, 3]], 'XXO...', 'D A D F'],
};
const N = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'], AIRE = [4, 9, 2, 7, 11, 4];
for (const [n, [, pts, arr, esp]] of Object.entries(A)) {
  const s = [...arr].map((m, i) => m === 'X' ? 0 : N[(AIRE[i] + (m === 'O' ? 0 : pts.find(p => p[0] === 6 - i)[1])) % 12]).filter(Boolean).join(' ');
  if (s !== esp) throw new Error(`${n}: suena ${s} y no ${esp}`);
}
const dib = (n, ancho) => `<div class="ac"><h3>${n} <small>${A[n][0]}</small></h3>${acorde({ ancho, trastes: 3, puntos: A[n][1], arriba: A[n][2] })}</div>`;
const pag = (pal, n, titulo, bajada, cuerpo) => ({ pal, html: `<header><h1>${titulo}</h1><p>${bajada}</p></header><main>${cuerpo}</main><footer><span>@mundoguitarrab</span><span>Mundo Guitarra</span><b>${n}</b></footer>` });
const P = [
  { pal: 'oro', html: `<img class="bg" src="${fondo(161)}"><div class="velo"></div><div class="tapa">${lab('Cuaderno', 150, -2, 'a')}${lab('de acordes', 104, 1)}</div><div class="bajo"><span>Los básicos, los lindos, los ritmos<br>y un plan de 15 minutos por día</span></div>${per('toca', 'left:50%;transform:translateX(-50%);top:660px;height:790px')}<div class="gratis">GRATIS</div><div class="pie">@mundoguitarrab</div>` },
  pag('azul', 3, 'Tus primeros 8 acordes', 'Con estos ya tocás cientos de canciones.', `<div class="ocho">${Object.keys(A).map(n => dib(n, 228)).join('')}</div>${dedos([1, 2, 3])}<div class="tip"><b>✕</b> esa cuerda no se toca &nbsp;&nbsp;·&nbsp;&nbsp; <b>○</b> suena al aire</div>`),
  pag('verde', 7, 'Acordes que van juntos', 'Tocá cada uno 4 tiempos y volvé a empezar.', [['La de mil canciones', ['Sol', 'Re', 'Mi menor', 'Do'], 'Está en todos lados: pop, rock y adoración.'], ['La melancólica', ['La menor', 'Sol', 'Do', 'Mi'], 'Mi mayor al final te pide volver a empezar.'], ['La de fogón', ['La', 'Re', 'Mi', 'La'], 'Tres acordes. Ideal para cantar entre todos.']]
    .map(([t, L, d]) => `<section><h2>${t}</h2><p>${d}</p><div class="cuatro">${L.map(n => dib(n, 175)).join('')}</div></section>`).join('')),
  pag('violeta', 11, 'Ritmo y plan del día', 'Quince minutos. Poco, pero todos los días.', `<section><h2>El ritmo comodín</h2><p>La mano no para nunca: donde está punteado, pasa sin tocar.</p><div class="centro">${rasgueo('A.AR.RAR', { ancho: 860 })}</div></section><section><h2>Tus 15 minutos</h2><div class="plan">${[['2', 'Afinar y calentar', '#f59a00'], ['4', 'Cambios de acordes', '#2b7bff'], ['3', 'Ritmo con metrónomo', '#e63946'], ['5', 'Una canción', '#7a4be0'], ['1', 'Anotar cómo te fue', '#1fa968']].map(([m, t, c]) => `<div style="background:${c}"><b>${m} min</b>${t}</div>`).join('')}</div></section><section><h2>Tachá los días</h2><div class="dias">${['L', 'M', 'M', 'J', 'V', 'S', 'D'].map(d => `<i>${d}</i>`).join('')}</div></section>`),
];
const css = p => `*{box-sizing:border-box;margin:0}@page{size:1080px 1528px;margin:0}body{width:1080px;height:1528px;overflow:hidden;position:relative;font-family:Inter,'Noto Color Emoji';color:${p.tinta};background:${p.papel};-webkit-print-color-adjust:exact;display:flex;flex-direction:column}
.bg{position:absolute;left:0;top:-196px;width:1080px;height:1920px;object-fit:cover}.velo{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,5,20,.5),rgba(8,5,20,.05) 40%,rgba(8,5,20,.1) 75%,rgba(8,5,20,.7))}
.lab{display:inline-block;white-space:nowrap;font-family:'DejaVu Sans';font-weight:700;letter-spacing:-2px;line-height:1.08;padding:14px 40px 18px;border:9px solid ${p.osc};border-radius:28px;background:#fff;box-shadow:0 12px 0 ${p.osc}}.lab.a{background:${p.ac}}.fila{margin-bottom:-4px}
.tapa{position:absolute;top:96px;left:0;right:0;text-align:center}.bajo{position:absolute;top:478px;left:0;right:0;text-align:center;color:#fff;font-size:42px;font-weight:800;line-height:1.3;text-shadow:0 3px 14px #000}.bajo span{display:inline-block;background:${p.osc};border-radius:26px;padding:16px 36px}.per{position:absolute}
.gratis{position:absolute;right:70px;top:690px;transform:rotate(9deg);background:${p.ac2};color:#fff;border:8px solid #fff;outline:8px solid ${p.osc};border-radius:28px;font-size:54px;font-weight:900;padding:16px 30px}.pie{position:absolute;left:0;right:0;bottom:30px;text-align:center;color:#fff;font-size:36px;font-weight:800;text-shadow:0 2px 10px #000}
header{background:${p.osc};color:#fff;padding:48px 64px 40px;border-bottom:14px solid ${p.ac}}h1{font-size:72px;font-weight:900;letter-spacing:-2px;line-height:1.05}header p{font-size:33px;font-weight:600;opacity:.9;margin-top:10px}
main{flex:1;padding:36px 64px 24px;display:flex;flex-direction:column;justify-content:space-evenly}footer{display:flex;justify-content:space-between;align-items:center;padding:0 64px 30px;font-size:27px;font-weight:700}footer b{background:${p.ac};border-radius:50%;width:58px;height:58px;display:flex;align-items:center;justify-content:center;font-size:28px;color:${p.osc}}
.ac{text-align:center}h3{font-size:35px;font-weight:900;white-space:nowrap;letter-spacing:-.5px}h3 small{font-size:27px;opacity:.6}.ocho{display:grid;grid-template-columns:repeat(4,1fr);gap:70px 10px}.cuatro{display:grid;grid-template-columns:repeat(4,1fr);margin-top:14px}.cuatro h3{font-size:30px}.cuatro h3 small{font-size:23px}
h2{font-size:42px;font-weight:900;color:${p.ac2}}section p{font-size:29px;font-weight:600;margin-top:2px}.centro{text-align:center;margin-top:16px}
.tip{background:#fff;border:5px solid ${p.osc};border-radius:26px;padding:24px;text-align:center;font-size:33px;font-weight:700}.dedos{display:flex;gap:44px;justify-content:center;font-size:34px;font-weight:700}.dedos span{display:flex;align-items:center;gap:12px}.dedos i{width:52px;height:52px;border-radius:50%;color:#fff;font:900 30px Inter;display:flex;align-items:center;justify-content:center}
.plan{display:flex;flex-direction:column;gap:12px;margin-top:14px}.plan div{color:#fff;border-radius:20px;padding:16px 30px;font-size:35px;font-weight:800;display:flex;gap:30px}.plan b{min-width:130px;font-weight:900}
.dias{display:flex;justify-content:space-between;margin-top:16px}.dias i{width:112px;height:112px;border:6px solid ${p.osc};border-radius:24px;background:#fff;font:900 40px Inter;display:flex;align-items:center;justify-content:center;opacity:.85}`;
(async () => {
  const sal = process.argv[2], b = await chromium.launch(), g = await b.newPage({ viewport: { width: 1080, height: 1528 }, deviceScaleFactor: 2 }); fs.mkdirSync(sal, { recursive: true });
  for (const [i, x] of P.entries()) {
    await g.setContent(`<!doctype html><meta charset="utf8"><style>${css(PAL[x.pal])}</style><body>${x.html}`);
    const mal = await g.evaluate(async () => { await document.fonts.ready; const m = document.querySelector('main'); return m && (m.scrollHeight > m.clientHeight + 2 || m.scrollWidth > m.clientWidth + 2); });
    if (mal) console.log('no entra la página', i + 1);
    await g.screenshot({ path: `${sal}/pag_${i + 1}.jpg`, type: 'jpeg', quality: 88 });
  }
  await b.close();
})();
