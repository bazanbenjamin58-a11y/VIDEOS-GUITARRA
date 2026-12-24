// Piezas de las láminas de Mundo Guitarra: diapasón, acordes, rasgueos, tablatura, etiquetas y marco.
const fs = require('fs'), path = require('path');
const RAIZ = path.join(__dirname, '..', '..');
const DEDO = { 1: '#2b7bff', 2: '#f59a00', 3: '#e63946', 4: '#1fa968', T: '#7a4be0' };
const NOTAS = ['Mi', 'La', 'Re', 'Sol', 'Si', 'Mi'];        // de la 6ª a la 1ª
const PAL = {
  oro: { fu: '#d65f00', osc: '#2a1a08', ac: '#ffc93c', ac2: '#ff8a1f', papel: '#fffaf0', tinta: '#2b1d10' },
  azul: { fu: '#1b62e0', osc: '#101f4a', ac: '#ffd23f', ac2: '#3d8bff', papel: '#ffffff', tinta: '#14224d' },
  verde: { fu: '#0b8055', osc: '#0f3b2c', ac: '#b6f03c', ac2: '#17a673', papel: '#fbfff6', tinta: '#123528' },
  violeta: { fu: '#7340e8', osc: '#24104d', ac: '#ff8be6', ac2: '#8a5bff', papel: '#fffaff', tinta: '#2a1757' },
  rojo: { fu: '#c81e2c', osc: '#4a0f18', ac: '#ffd23f', ac2: '#e0333f', papel: '#fffaf5', tinta: '#43131b' },
  turquesa: { fu: '#087f80', osc: '#06363d', ac: '#ffd23f', ac2: '#10a5a5', papel: '#f8fffe', tinta: '#0b3439' },
};
const dataUri = f => `data:image/${f.endsWith('.png') ? 'png' : 'jpeg'};base64,` + fs.readFileSync(f).toString('base64');
const fondo = n => dataUri(path.join(RAIZ, 'fondos', fs.readdirSync(path.join(RAIZ, 'fondos')).find(f => f.startsWith(`fondo_${n}_`))));

let uid = 0;
// diapasón vertical: 6ª a la izquierda. puntos: [cuerda, traste, dedo]; arriba: 'X' u 'O' de la 6ª a la 1ª
function acorde({ puntos = [], arriba = '', trastes = 4, primero = 1, ancho = 400, nombres = true, numeros = false, cejilla = null, color = null, notas = null, mini = false }) {
  const id = 'd' + (++uid), x0 = mini ? 40 : 60, dx = 64, y0 = mini ? 76 : 92, dy = mini ? 118 : 112, R = mini ? 33 : 30, W = x0 * 2 + dx * 5, H = y0 + dy * trastes + (nombres ? 74 : 26);
  const sx = c => x0 + (6 - c) * dx, fy = t => y0 + (t - primero + 0.5) * dy;
  let s = `<svg viewBox="0 0 ${W} ${H}" width="${ancho}" xmlns="http://www.w3.org/2000/svg"><defs>
  <linearGradient id="${id}m" x1="0" x2="1"><stop offset="0" stop-color="#3c2214"/><stop offset=".12" stop-color="#5e3821"/><stop offset=".5" stop-color="#6d4328"/><stop offset=".88" stop-color="#57331e"/><stop offset="1" stop-color="#341c10"/></linearGradient>
  <linearGradient id="${id}t" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fdfdfd"/><stop offset=".5" stop-color="#b9bcc4"/><stop offset="1" stop-color="#6f727c"/></linearGradient>
  <linearGradient id="${id}c" x1="0" x2="1"><stop offset="0" stop-color="#f6e3b4"/><stop offset=".5" stop-color="#caa55e"/><stop offset="1" stop-color="#8f6d33"/></linearGradient>
  <linearGradient id="${id}n" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#d9dde6"/><stop offset="1" stop-color="#9aa0ad"/></linearGradient>
  <filter id="${id}s" x="-40%" y="-40%" width="180%" height="190%"><feDropShadow dx="0" dy="5" stdDeviation="4" flood-color="#000" flood-opacity=".5"/></filter></defs>`;
  s += `<rect x="${x0 - 26}" y="${y0 - 4}" width="${dx * 5 + 52}" height="${dy * trastes + 10}" rx="6" fill="url(#${id}m)" filter="url(#${id}s)"/>`;
  for (let i = 0; i < 16; i++) s += `<path d="M${x0 - 22 + i * 24} ${y0} q${(i % 3 - 1) * 6} ${dy * trastes / 2} ${(i % 2 ? 3 : -3)} ${dy * trastes}" stroke="#2a150b" stroke-opacity=".28" stroke-width="${1 + i % 3 * .6}" fill="none"/>`;
  for (let t = primero; t < primero + trastes; t++) {
    const y = fy(t), n = ((t - 1) % 12) + 1;
    if ([3, 5, 7, 9].includes(n)) s += `<circle cx="${x0 + dx * 2.5}" cy="${y}" r="13" fill="#f3ecdc" opacity=".55"/>`;
    if (n === 12) s += `<circle cx="${x0 + dx * 1.5}" cy="${y}" r="13" fill="#f3ecdc" opacity=".55"/><circle cx="${x0 + dx * 3.5}" cy="${y}" r="13" fill="#f3ecdc" opacity=".55"/>`;
  }
  for (let i = 1; i <= trastes; i++) s += `<rect x="${x0 - 26}" y="${y0 + i * dy - 4}" width="${dx * 5 + 52}" height="8" rx="4" fill="url(#${id}t)"/>`;
  if (primero === 1) s += `<rect x="${x0 - 28}" y="${y0 - 14}" width="${dx * 5 + 56}" height="18" rx="5" fill="#fff6e0" stroke="#b9a77c" stroke-width="2"/>`;
  else s += `<rect x="${x0 - 26}" y="${y0 - 4}" width="${dx * 5 + 52}" height="8" rx="4" fill="url(#${id}t)"/><text x="${x0 - 40}" y="${fy(primero) + 12}" text-anchor="end" font-family="Inter" font-weight="800" font-size="34" fill="currentColor">${primero}</text>`;
  for (let c = 6; c >= 1; c--) {
    const g = 1.8 + (c - 1) * 1.05, x = sx(c);
    s += `<rect x="${x - g / 2 + 2}" y="${y0 - 6}" width="${g}" height="${dy * trastes + 12}" fill="#000" opacity=".35"/><rect x="${x - g / 2}" y="${y0 - 8}" width="${g}" height="${dy * trastes + 14}" fill="url(#${id}${c > 3 ? 'c' : 'n'})"/>`;
  }
  [...arriba].forEach((m, i) => {
    const x = x0 + i * dx, y = y0 - 48;
    if (m === 'X') s += `<g stroke="#e63946" stroke-width="8" stroke-linecap="round"><path d="M${x - 14} ${y - 14}L${x + 14} ${y + 14}M${x + 14} ${y - 14}L${x - 14} ${y + 14}"/></g>`;
    if (m === 'O') s += `<circle cx="${x}" cy="${y}" r="15" fill="none" stroke="#1fa968" stroke-width="7"/>`;
  });
  if (cejilla) { const [a, b, t, d] = cejilla; s += `<rect x="${sx(a) - 27}" y="${fy(t) - 27}" width="${sx(b) - sx(a) + 54}" height="54" rx="27" fill="${color || DEDO[d]}" stroke="#fff" stroke-width="5" filter="url(#${id}s)"/><text x="${sx(a)}" y="${fy(t) + 13}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#fff">${d}</text>`; }
  for (const [c, t, d, col] of puntos) {
    const largo = String(d ?? '').length;
    s += `<circle cx="${sx(c)}" cy="${fy(t)}" r="${R}" fill="${col || color || DEDO[d] || '#2b7bff'}" stroke="#fff" stroke-width="5" filter="url(#${id}s)"/><text x="${sx(c)}" y="${fy(t) + (largo > 2 ? 9 : largo > 1 ? 11 : mini ? 16 : 14)}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="${largo > 2 ? 24 : largo > 1 ? 30 : mini ? 46 : 38}" fill="#fff">${d ?? ''}</text>`;
  }
  if (nombres) NOTAS.forEach((n, i) => { s += `<text x="${x0 + i * dx}" y="${y0 + dy * trastes + 52}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="31" fill="currentColor">${(notas && notas[i]) || n}</text>`; });
  if (numeros) for (let i = 0; i < 6; i++) s += `<text x="${x0 + i * dx}" y="${y0 - 34}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="currentColor">${6 - i}ª</text>`;
  return s + '</svg>';
}

// rasgueo: 'A' abajo, 'R' arriba, '.' pasa sin tocar, '>' antes = acento
function rasgueo(patron, { ancho = 860, cuenta = null, color = '#2b7bff', color2 = '#f59a00' } = {}) {
  const pasos = patron.match(/>?[AR.x]/g), n = pasos.length, w = 100, H = 270;
  cuenta = cuenta || pasos.map((_, i) => (i % 2 ? 'y' : String(i / 2 + 1)));
  let s = `<svg viewBox="0 0 ${n * w} ${H}" width="${ancho}" xmlns="http://www.w3.org/2000/svg">`;
  pasos.forEach((p, i) => {
    const x = i * w + w / 2, fuerte = p[0] === '>', m = p.slice(-1), col = m === 'A' ? color : color2, g = fuerte ? 26 : 19;
    if (i % 2 === 0) s += `<rect x="${x - w / 2 + 4}" y="4" width="${w - 8}" height="${H - 8}" rx="20" fill="currentColor" opacity=".06"/>`;
    if (m === '.') s += `<path d="M${x} 50V150" stroke="currentColor" stroke-opacity=".28" stroke-width="7" stroke-dasharray="4 16" stroke-linecap="round"/>`;
    else if (m === 'x') s += `<path d="M${x - 24} 76L${x + 24} 124M${x + 24} 76L${x - 24} 124" stroke="#e63946" stroke-width="13" stroke-linecap="round"/>`;
    else {
      const [a, b] = m === 'A' ? [32, 172] : [172, 32], d = m === 'A' ? -1 : 1;
      s += `<path d="M${x} ${a}V${b + d * 30}" stroke="${col}" stroke-width="${g}" stroke-linecap="round"/><path d="M${x - 34} ${b + d * 42}L${x} ${b}L${x + 34} ${b + d * 42}" fill="none" stroke="${col}" stroke-width="${g}" stroke-linecap="round" stroke-linejoin="round"/>`;
    }
    s += `<text x="${x}" y="238" text-anchor="middle" font-family="Inter" font-weight="900" font-size="${cuenta[i] === 'y' ? 38 : 50}" fill="currentColor" opacity="${cuenta[i] === 'y' ? .6 : 1}">${cuenta[i]}</text>`;
  });
  return s + '</svg>';
}

// tablatura: notas [x 0..100, cuerda, texto, color?]; extra: svg suelto con px(x), py(cuerda)
function tab(notas, { ancho = 420, alto = 250, extra = null, cuerdas = 6, chico = false } = {}) {
  const W = ancho, H = alto, y0 = 46, dy = (H - 92) / (cuerdas - 1), px = x => 40 + x * (W - 80) / 100, py = c => y0 + (c - 1) * dy;
  let s = `<svg viewBox="0 0 ${W} ${H}" width="${W}" xmlns="http://www.w3.org/2000/svg">`;
  for (let c = 1; c <= cuerdas; c++) s += `<path d="M12 ${py(c)}H${W - 12}" stroke="currentColor" stroke-opacity=".5" stroke-width="${2 + (c - 1) * .5}"/>`;
  s += `<path d="M12 ${py(1)}V${py(cuerdas)}M${W - 12} ${py(1)}V${py(cuerdas)}" stroke="currentColor" stroke-opacity=".5" stroke-width="3"/>`;
  if (extra) s += extra(px, py);
  for (const [x, c, t, col] of notas) {
    const w = chico ? 22 + String(t).length * 14 : 26 + String(t).length * 17, h = chico ? 28 : 46;
    s += `<rect x="${px(x) - w / 2}" y="${py(c) - h / 2}" width="${w}" height="${h}" rx="${chico ? 8 : 13}" fill="${col || '#2b7bff'}"/><text x="${px(x)}" y="${py(c) + (chico ? 8 : 12)}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="${chico ? 24 : 33}" fill="#fff">${t}</text>`;
  }
  return s + '</svg>';
}

// avance: un mastilcito con el traste actual encendido
function avance(i, n, p) {
  const W = 960, H = 54, w = W / n;
  let s = `<svg viewBox="-6 -6 ${W + 12} ${H + 12}" width="${W + 12}" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="av" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#7a4c2d"/><stop offset=".5" stop-color="#5b3520"/><stop offset="1" stop-color="#3a2013"/></linearGradient></defs>
  <rect x="-4" y="-4" width="${W + 8}" height="${H + 8}" rx="12" fill="${p.osc}"/><rect width="${W}" height="${H}" rx="8" fill="url(#av)"/><rect x="${(i - 1) * w}" width="${w}" height="${H}" fill="${p.ac}" opacity=".28"/>`;
  for (let k = 1; k < n; k++) s += `<rect x="${k * w - 2.5}" width="5" height="${H}" fill="#d4d7de"/>`;
  for (let k = 1; k <= n; k++) if ([3, 5, 7, 9].includes(k) && k !== i) s += `<circle cx="${(k - .5) * w}" cy="${H / 2}" r="7" fill="#f3ecdc" opacity=".8"/>`;
  for (let c = 0; c < 6; c++) s += `<rect y="${6 + c * 8.2}" width="${W}" height="${1 + c * .35}" fill="#e9dcc0" opacity=".75"/>`;
  return s + `<circle cx="${(i - .5) * w}" cy="${H / 2}" r="21" fill="${p.ac}" stroke="#fff" stroke-width="5"/><text x="${(i - .5) * w}" y="${H / 2 + 9}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="25" fill="${p.osc}">${i}</text></svg>`;
}

const per = (n, st) => `<img class="per" src="${dataUri(path.join(process.env.PERSONAJES, n + '.png'))}" style="${st}">`;
const sello = (t, st, tipo = 'c') => `<div class="sello s${tipo}" style="${st}">${t}</div>`;
const lab = (t, tipo = 'b', giro = 0, tam = 64) => `<div class="fila"><span class="lab ${tipo}" style="transform:rotate(${giro}deg);font-size:${tam}px">${t}</span></div>`;
const junto = (a, b, ta = 54, tb = 68) => `<div class="junto"><span class="lab a" style="transform:rotate(-2deg);font-size:${ta}px">${a}</span><span class="lab b" style="transform:rotate(.8deg);font-size:${tb}px">${b}</span></div>`;
const pasos = L => `<ol class="pasos">${L.map((t, i) => `<li><i>${i + 1}</i><span>${t}</span></li>`).join('')}</ol>`;
const tip = (t, ic = '💡') => `<div class="tip"><b>${ic}</b><span>${t}</span></div>`;
const dedos = (L = [1, 2, 3]) => `<div class="dedos">${L.map(d => `<span><i style="background:${DEDO[d]}">${d}</i>${{ 1: 'índice', 2: 'mayor', 3: 'anular', 4: 'meñique' }[d]}</span>`).join('')}</div>`;

const CSS = p => `*{box-sizing:border-box;margin:0;padding:0}body{width:1080px;height:1350px;overflow:hidden;font-family:Inter,'Noto Color Emoji',sans-serif;color:${p.tinta}}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;background:${p.osc}}
.bg{position:absolute;left:0;width:1080px;height:1920px;object-fit:cover}.bg.q{filter:blur(7px) brightness(.72) saturate(1.12);transform:scale(1.04)}
.velo{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,5,20,.38),rgba(8,5,20,0) 24%,rgba(8,5,20,0) 62%,rgba(8,5,20,.72))}
.pill{position:absolute;top:34px;left:50%;transform:translateX(-50%);white-space:nowrap;background:${p.osc};color:#fff;font:800 25px 'DejaVu Sans',Inter;letter-spacing:.5px;padding:10px 12px 10px 24px;border-radius:30px;display:flex;gap:14px;align-items:center}
.pill b{background:${p.ac};color:${p.osc};border-radius:20px;padding:4px 14px}
.tit{position:absolute;top:112px;left:0;right:0;text-align:center}.junto{display:flex;justify-content:center;align-items:center;gap:14px}.fila{margin-bottom:-4px}
.lab{display:inline-block;white-space:nowrap;font-family:'DejaVu Sans';font-weight:700;text-transform:uppercase;letter-spacing:-1px;line-height:1.08;padding:10px 26px 12px;border:7px solid ${p.osc};border-radius:20px;background:#fff;color:${p.osc};box-shadow:0 9px 0 ${p.osc}}
.lab.a{background:${p.ac}}.lab.c{background:${p.ac2};color:#fff}
.hoja{position:absolute;left:54px;right:54px;top:236px;bottom:182px;background:${p.papel};border:7px solid ${p.osc};border-radius:44px;box-shadow:0 13px 0 ${p.osc},0 34px 60px rgba(0,0,0,.45);padding:40px 44px;display:flex;flex-direction:column;gap:26px}
.dos{display:flex;gap:34px;align-items:center;flex:1}.dos>svg{flex:none}.col{flex:1;display:flex;flex-direction:column;gap:24px}
h2{font-size:58px;font-weight:900;letter-spacing:-1.5px;line-height:1.04}h3{font-size:40px;font-weight:900;letter-spacing:-.5px}p{font-size:35px;line-height:1.32;font-weight:500}
.pasos span,.tip span,p{text-wrap:pretty}.pasos{list-style:none;display:flex;flex-direction:column;gap:22px}.pasos li{display:flex;gap:18px;font-size:39px;line-height:1.24;font-weight:600}.pasos i{flex:none;width:52px;height:52px;border-radius:50%;background:${p.osc};color:#fff;font:900 29px Inter;display:flex;align-items:center;justify-content:center}
.pasos b,p b,.tip span b{font-weight:900;color:${p.fu}}
.tip{display:flex;gap:18px;align-items:center;background:color-mix(in srgb,${p.ac} 34%,white);border:4px dashed ${p.osc};border-radius:26px;padding:20px 26px;font-size:36px;font-weight:700;line-height:1.24}.tip>b{font-size:46px;line-height:1}
.dedos{display:flex;gap:26px;justify-content:center;font-size:29px;font-weight:700}.dedos span{display:flex;align-items:center;gap:10px}.dedos i{width:42px;height:42px;border-radius:50%;color:#fff;font:900 25px Inter;display:flex;align-items:center;justify-content:center}
.pie{position:absolute;left:54px;right:54px;bottom:104px;display:flex;justify-content:space-between;align-items:center;color:#fff;font-size:31px;font-weight:800;text-shadow:0 3px 8px rgba(0,0,0,.7)}.pie em{font-style:normal;background:${p.ac};color:${p.osc};text-shadow:none;border-radius:30px;padding:8px 24px;font-weight:900}
.av{position:absolute;left:54px;bottom:30px}.per{position:absolute;filter:drop-shadow(0 16px 18px rgba(0,0,0,.45))}
.sello{position:absolute;background:${p.ac2};color:#fff;border:7px solid #fff;outline:7px solid ${p.osc};border-radius:26px;font:700 42px 'DejaVu Sans',Inter;padding:16px 28px;text-align:center;line-height:1.12;box-shadow:0 16px 30px rgba(0,0,0,.45)}
.sb{background:#fff;color:${p.osc};border-color:${p.ac}}.sa{background:${p.ac};color:${p.osc}}
.par{display:grid;grid-template-columns:1fr 1fr;gap:10px 20px;justify-items:center}.par .n{font-size:44px;font-weight:900;text-align:center;margin-bottom:2px}.par .q{font-size:32px;font-weight:600;text-align:center;line-height:1.24;max-width:410px}
table{border-collapse:separate;border-spacing:0 12px;width:100%}td,th{text-align:center;font-size:36px;font-weight:800;padding:15px 6px}th{font-size:26px;font-weight:800;opacity:.75;padding:0}
`;

// arma una lámina completa
function lamina(c, i, n, l) {
  const p = PAL[c.pal], f = l.fondo || c.fondo;
  return `<!doctype html><meta charset="utf8"><style>${CSS(p)}${c.css || ''}</style><div class="s"><img class="bg ${l.nitido ? '' : 'q'}" style="top:${l.sube ?? c.sube ?? -230}px" src="${fondo(f)}"><div class="velo"></div>
  <div class="pill">MUNDO GUITARRA <b>${c.ficha}</b></div>${l.titulo ? `<div class="tit" style="${l.alto ? `top:${l.alto}px` : ''}">${l.titulo}</div>` : ''}${l.libre || ''}${l.hoja ? `<div class="hoja" style="${l.top ? `top:${l.top}px` : ''}">${l.hoja}</div>` : ''}
  <div class="pie"><span>@mundoguitarrab</span>${i < n ? '<em>Deslizá ▸</em>' : '<em>Guardalo 🔖</em>'}</div><div class="av">${avance(i, n, p)}</div></div>`;
}
module.exports = { per, sello, acorde, rasgueo, tab, lab, junto, pasos, tip, dedos, lamina, dataUri, DEDO, PAL };
