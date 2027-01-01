import { createHub } from './hub.js';
// Pause, full screen, "about the game" and erasing the saved progress
const ABOUT = `<h2>Новосибирск</h2>
<p>Прогулка по зимнему городу, построенному по картам и спутниковым высотам: центр, север и левый берег до площади Маркса и дальше. Сделано для удовольствия, бесплатно и без рекламы.</p>
<p>Игра неофициальная. Город похож на настоящий, но упрощён: дома, вывески, расписания и номера могут отличаться от сегодняшних, поэтому не используйте игру как карту или навигатор. Названия магазинов и организаций принадлежат их владельцам и взяты из открытых карт, никто из них не связан с игрой. Прохожие, их разговоры и радиопередачи выдуманы.</p>
<h3>Что игра хранит</h3><p>Место, где вы остановились, настройки, деньги и снимки для альбома лежат только в вашем браузере и никуда не отправляются. Учётной записи, счётчиков и рекламы нет. Стереть всё можно в настройках.</p>
<h3>Нашли ошибку</h3><p>Напишите в <a href="https://github.com/rainy-snow-lab/nsk/issues" target="_blank" rel="noopener">обсуждения проекта на GitHub</a>. Там же <a href="https://github.com/rainy-snow-lab/nsk" target="_blank" rel="noopener">исходный код</a>.</p>
<h3>Карта и рельеф</h3><p>Улицы, дома, остановки и вывески: © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">участники OpenStreetMap</a> (лицензия ODbL) и <a href="https://docs.overturemaps.org/attribution/" target="_blank" rel="noopener">Overture Maps</a>. Рельеф: Copernicus DEM, © DLR e.V. 2010–2014 и © Airbus Defence and Space GmbH 2014–2018, предоставлено COPERNICUS, Европейским союзом и ESA.</p>
<h3>Модели и звуки</h3><p>Люди: Microsoft Rocketbox (MIT), зимняя одежда сделана для игры. Машины: DanielZhabotinsky, goooddenis, razor24, alexnazario63, prephonat, Livagof, SevKa, tnnv, egelsky (Sketchfab, CC BY 4.0), фургон из Webots (Apache 2.0). Собаки, лиса, марал и верблюд: 0 A.D., © Wildfire Games (CC BY-SA 3.0). Звери зоопарка: Nyilonelycompany, dinomaster, victory_mirosya, tommar49, fromthestone, saraminarai, PusztaiAndras, aumakua, darwinmuseum.ru, Yapoco, cmp_innovation_studio (Sketchfab, CC BY 4.0), белый медведь: cedes (CC BY-SA 4.0). Мебель за окнами: longtail, shedmon, undereality, darya-web, glezova, thethieme, Ankledot, LorenzoDrago, sergeilihandristov, MikhailKadilnikov, Urpo, idmental.id, topfrank2013, matejbiskup97, Blender3D, barism09, Irina.Tuchna, GreenG, knik211, kilicarslan (Sketchfab, <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>). Модели изменены.</p>
<p>Несколько сотен настоящих дорожных знаков: © участники <a href="https://www.mapillary.com" target="_blank" rel="noopener">Mapillary</a> (CC BY-SA 4.0), остальные расставлены по правилам. Рисунки сделаны по ГОСТ Р 52290.</p><p>Записи птиц, собак, поезда и самолёта: ESC-50 / Freesound (CC0). Голоса синтезированы программами Silero и Kokoro, настоящие люди не говорят. Движок: three.js (MIT). <a href="https://github.com/rainy-snow-lab/nsk/blob/main/licenses.txt" target="_blank" rel="noopener">Полный список со ссылками</a>.</p>
<button id="abtX">Закрыть</button>`;
export function createMenu({ canvas, isTouch, started, busy, paused, setPaused, audio, settings, save, release, act, info }) {
  const $ = id => document.getElementById(id), A = $('abt'), root = document.documentElement; let from = null;
  const about = on => { if (on && !$('abtX')) { $('abtc').innerHTML = ABOUT; $('abtX').onclick = () => about(false); } A.classList.toggle('on', on); if (on) { from = document.activeElement; release(); $('abtc').scrollTop = 0; $('abtX').focus({ preventScroll: true }); } else if (from && from.focus) from.focus(); };
  const lock = () => { if (!isTouch) try { const p = canvas.requestPointerLock(); if (p && p.catch) p.catch(() => {}); } catch (e) {} };
  const pause = (on, grab) => { if (on === paused() || on && !started()) return; setPaused(on); hub.show(on); audio(!on); if (on) { save(); release(); } else { canvas.focus?.(); if (grab) lock(); } };
  const fsOn = !!(root.requestFullscreen && document.fullscreenEnabled), full = () => { if (document.fullscreenElement) document.exitFullscreen(); else root.requestFullscreen({ navigationUI: 'hide' }).then(() => { if (isTouch) screen.orientation?.lock?.('landscape').catch(() => {}); }).catch(() => {}); };
  const name = () => { for (const b of ['setF']) { $(b).textContent = document.fullscreenElement ? 'Обычный экран' : 'На весь экран'; if (!fsOn) $(b).style.display = 'none'; } }; name(); document.addEventListener('fullscreenchange', name);
  const home = () => { save(); location.reload(); };
  const hub = createHub({ isTouch, act, info, close: grab => pause(false, grab), settings: t => settings(true, t), home, seg: k => [...document.querySelectorAll('#set .seg[data-k=' + k + '] button')] });
  $('setF').onclick = full; $('setI').onclick = $('abtB').onclick = () => about(true); $('setM').onclick = home;
  { const b = $('setR'), t = b.textContent; let armed = 0; b.onclick = () => { if (Date.now() - armed > 6000) { armed = Date.now(); b.textContent = 'Точно стереть всё?'; setTimeout(() => { b.textContent = t; }, 6000); return; } window.noSave = true; try { for (const k of Object.keys(localStorage)) if (k.startsWith('zael-')) localStorage.removeItem(k); } catch (e) {} location.reload(); }; }
  A.addEventListener('click', e => { if (e.target === A) about(false); });
  // Esc gives the mouse back to the system: that is a pause, unless a panel asked for the mouse
  let own = false; const exit = document.exitPointerLock && document.exitPointerLock.bind(document); if (exit) document.exitPointerLock = () => { if (document.pointerLockElement) own = true; exit(); };
  document.addEventListener('pointerlockchange', () => { if (document.pointerLockElement) return; if (own) { own = false; return; } setTimeout(() => { if (started() && !document.pointerLockElement && !busy() && !A.classList.contains('on')) pause(true); }, 120); });
  addEventListener('keydown', e => { const esc = e.code === 'Escape'; if (A.classList.contains('on')) { if (esc) about(false); if (e.key !== 'Tab' && !/^(Arrow|Page|Home|End|Space|Enter)/.test(e.code)) e.stopPropagation(); return; }
    if (!started() || e.repeat && !(paused() && /^Arrow/.test(e.code))) return; if (paused()) { hub.key(e); if (e.code !== 'Enter' && e.code !== 'Space') e.stopImmediatePropagation(); } else if ((esc || e.code === 'Pause') && !busy()) pause(true); }, true);
  return { pause, about, lock, get open() { return A.classList.contains('on'); } };
}
// ------------------------------------------------------------------ how to play: the keys of the moment, the city menu (Tab), the first minutes
const KEYS = {
  walk: ['Пешком', ['W A S D', 'идти'], ['Мышь', 'осмотреться'], ['Shift', 'бежать'], ['E', 'сесть в машину, войти, взять'], ['C', 'посмотреть на себя сбоку']],
  car: ['За рулём', ['W', 'газ'], ['S', 'тормоз, потом назад'], ['A D', 'руль'], ['Пробел', 'ручник'], ['C', 'из салона или снаружи'], ['X', 'посмотреть назад'], ['R', 'радио'], ['H', 'сигнал'], ['Z', 'дворники'], ['E', 'выйти']],
  ski: ['На лыжах', ['W', 'толкаться'], ['A D', 'повернуть'], ['S', 'тормозить'], ['Пробел', 'прыжок'], ['C', 'вид'], ['L', 'другая горка'], ['K', 'снять лыжи']],
  bus: ['Водитель автобуса', ['W', 'ехать'], ['S', 'тормозить'], ['H', 'сигнал'], ['E', 'двери']],
  ride: ['В транспорте и метро', ['W A S D', 'ходить, в вагон метро и обратно'], ['Мышь', 'осмотреться'], ['E', 'сесть, встать, в автобус и обратно']],
  home: ['Дома и в подъезде', ['W A S D', 'идти'], ['Мышь', 'посмотреть на предмет'], ['E', 'открыть, включить, взять, позвонить'], ['Shift', 'быстрее']],
};
// the line at the bottom of the screen shows the few that one cannot do without
const SHORT = { walk: ['', ['W A S D', 'идти'], ['Мышь', 'осмотреться'], ['Shift', 'бежать'], ['E', 'сесть, войти, взять']], car: ['', ['W A S D', 'ехать'], ['Пробел', 'ручник'], ['C', 'сменить вид'], ['R', 'радио'], ['E', 'выйти']], ski: ['', ['W', 'толкаться'], ['A D', 'повернуть'], ['Пробел', 'прыжок'], ['K', 'снять лыжи']] };
// the same moments with a pad in the hands
const PADS = {
  walk: ['', ['@LS', 'идти'], ['@RS', 'осмотреться'], ['@RT', 'бежать'], ['@A', 'сесть в машину, войти, взять'], ['@Y', 'посмотреть на себя сбоку']],
  car: ['', ['@RT', 'газ'], ['@LT', 'тормоз, потом назад'], ['@LS', 'руль'], ['@B', 'ручник'], ['@Y', 'из салона или снаружи'], ['@LB', 'посмотреть назад'], ['@RB', 'радио'], ['@X', 'сигнал'], ['@A', 'выйти']],
  ski: ['', ['@LS', 'толкаться, повернуть, тормозить'], ['@RT', 'быстрее'], ['@B', 'прыжок'], ['@Y', 'вид'], ['@LF', 'другая горка'], ['@DN', 'снять лыжи']],
  bus: ['', ['@RT', 'ехать'], ['@LT', 'тормозить'], ['@X', 'сигнал'], ['@A', 'двери']],
  ride: ['', ['@LS', 'ходить, в вагон метро и обратно'], ['@RS', 'осмотреться'], ['@A', 'сесть, встать, в автобус и обратно']],
  home: ['', ['@LS', 'идти'], ['@RS', 'посмотреть на предмет'], ['@A', 'открыть, включить, взять, позвонить'], ['@RT', 'быстрее']],
}, TP = { G: 'UP', T: 'X', V: 'RG', K: 'DN', C: 'Y', 2: 'LF', Esc: 'ST' };
const ALL = ['В любой момент', ['Tab', 'меню, пауза'], ['G', 'карта, поиск, перенестись'], ['T', 'подогнать машину'], ['K', 'надеть лыжи'], ['L', 'на лыжную горку'], ['1', 'новогодний вечер'], ['6', 'Стоянка два дня'], ['2', 'альбом города'], ['4', 'дневник города'], ['5', 'план зоопарка'], ['3', 'магазин и дом'], ['I', 'работа'], ['V', 'фотография'], ['J', 'салют'], ['N', 'время суток'], ['B', 'погода'], ['M', 'звук'], ['P', 'качество графики'], ['U', 'скрыть надписи'], ['O', 'настройки']];
const el = (q, c, x) => { const e = document.createElement(q); if (c) e.className = c; if (x !== undefined) e.textContent = x; return e; };
const caps = (box, k) => { const e = el(k.includes(' ') ? 'span' : 'kbd', k.includes(' ') ? 'caps' : ''); e.dataset.cap = k; box.append(e); return box; };   // drawn by pad.js
export function keyTable(box) { for (const [h, ...L] of [...Object.values(KEYS).slice(0, 3), KEYS.ride, KEYS.home, ALL, KEYS.bus]) { const s = el('div', 'kt'); s.dataset.kb = ''; s.append(el('h3', '', h)); for (const [k, t] of L) { const r = el('p'); r.append(caps(el('span'), k), el('em', '', t)); s.append(r); } box.append(s); } }
// a hint that begins with a key shows it as a key; the text itself may hold names from the map, so it is never read as html
export function hintText(box, t) { if (box._t === t && box.textContent) return; box._t = t; const m = /^(E) — (.*)$/s.exec(t); box.textContent = ''; if (m) { const s = m[2]; box.append(el('kbd', '', m[1]), s[0].toUpperCase() + s.slice(1)); } else box.textContent = t; }
export function createHelp({ pad = { get pad() { return false; }, on() {} }, running = () => false, quest = () => null, canvas, isTouch, started, busy, paused, mode, act, menu, player, yaw, far, driving }) {
  const $ = id => document.getElementById(id), bar = $('keys'), tip = $('tip'), seen = new Set(); let now = '', barT = 0, noLock = false;
  document.addEventListener('pointerlockerror', () => { noLock = true; });
  // ---- the line of keys at the bottom: in full when the situation is new, then only the way to the menu
  const draw = full => { const Q = quest(); if (Q) { bar.textContent = ''; bar.classList.add('full'); for (const [k, t] of Q) { const r = el('span'); caps(r, k); r.append(t); bar.append(r); } return; } bar.textContent = ''; bar.classList.toggle('full', full); const L = full ? (pad.pad ? PADS : SHORT[now] ? SHORT : KEYS)[now].slice(1) : [], row = (k, t) => { const r = el('span'); caps(r, k); r.append(t); bar.append(r); }; for (const [k, t] of L) row(k, k === 'Мышь' && noLock ? 'с нажатой кнопкой: ' + t : t); row('Tab', 'меню'); }; pad.on(() => { if (now) draw(bar.classList.contains('full')); if (steps) put(si); });
  if (!isTouch) addEventListener('keydown', e => { if (!started() || paused() || /INPUT|TEXTAREA/.test(e.target?.tagName || '') || busy() || quest()) return; const c = e.code; if (c === 'Tab') { e.preventDefault(); if (!e.repeat) menu(); } else if (c === 'F1') { e.preventDefault(); if (!e.repeat) act('keys'); } }, true);
  // ---- the first minutes: one thing at a time, each is ticked when it has been done
  const key = 'zael-tut'; let steps = null, si = 0, st = 0, ok = 0, x0 = 0, z0 = 0, y0 = 0, turn = 0, did = false;
  const STEPS = isTouch ? [['Идти', 'ведите левым пальцем по экрану', () => far(x0, z0) > 2.5], ['Осмотреться', 'ведите правым пальцем', () => turn > 0.5], ['Войти, сесть, взять', 'жёлтая кнопка справа: она появляется рядом с машиной, дверью, остановкой', () => false, 9], ['Всё остальное', 'в меню: кнопка с тремя полосками слева вверху', () => did, 9]]
    : [['Идти', 'W A S D', () => far(x0, z0) > 2.5], ['Осмотреться', 'Мышь', () => turn > 0.5], ['Бежать', 'Shift', () => did || running()], ['Войти, сесть в машину, взять', 'E', () => false, 9], ['Всё остальное: меню', 'Tab', () => did]];
  const put = i => { si = i; st = 0; ok = 0; did = false; turn = 0; [x0, z0] = player(); y0 = yaw(); tip.textContent = ''; const q = STEPS[i]; if (!q) return end(); const b = el('b', '', q[0]); if (isTouch) tip.append(b, el('span', '', q[1])); else { tip.append(caps(el('span'), q[1]), b); if (q[1] === 'Мышь') tip.append(el('i', 'kbo', noLock ? 'с нажатой левой кнопкой' : document.pointerLockElement ? '' : 'щёлкните по игре и ведите')); if (q[1] === 'Shift') tip.append(el('i', 'kbo', 'вместе с W')); } const u = el('u'); STEPS.forEach((_, n) => u.append(el('s', n < i ? 'y' : n === i ? 'n' : ''))); tip.append(u); tip.classList.remove('ok'); };
  const end = () => { steps = null; tip.classList.remove('on'); document.body.classList.remove('tip'); try { localStorage.setItem(key, '1'); } catch (e) {} };
  const begin = () => { steps = STEPS; tip.classList.add('on'); document.body.classList.add('tip'); put(0); };
  if (isTouch) $('bS').addEventListener('click', () => { did = true; }); else addEventListener('keydown', e => { if (!steps) return; if (e.code === (STEPS[si][1] === 'Shift' ? 'ShiftLeft' : 'Tab') || STEPS[si][1] === 'Shift' && e.code === 'ShiftRight') did = true; }, true);
  return { get noLock() { return noLock; }, again() { begin(); },
    start() { let v = null; try { v = localStorage.getItem(key); } catch (e) {} if (!v) setTimeout(() => { if (!quest()) begin(); }, 1500); },
    tick(dt) { const q = quest(), m = q ? 'quest' + mode() + q.map(r => r[0]).join() : mode(); if (q && steps) { steps = null; tip.classList.remove('on'); document.body.classList.remove('tip'); } if (!isTouch) { if (q) { if (m !== now) { now = m; draw(true); } } else if (m !== now) { now = m; if (!seen.has(m)) { seen.add(m); barT = 24; draw(true); } else { barT = 0; draw(false); } } else if (barT > 0 && (barT -= dt) <= 0) draw(false); const g = noLock && !busy() ? 'grab' : ''; if (canvas.style.cursor !== g) canvas.style.cursor = g; }
      if (!steps || busy() || paused()) return; if (m !== 'walk' && si < 3) { end(); return; } const y = yaw(); turn += Math.abs(Math.atan2(Math.sin(y - y0), Math.cos(y - y0))); y0 = y; st += dt; if (ok) { if ((ok -= dt) <= 0) put(si + 1); } else if (STEPS[si][2]()) { ok = 0.8; tip.classList.add('ok'); } else if (st > (STEPS[si][3] || 25)) put(si + 1); } };
}
// ------------------------------------------------------------------ the first screen: go on, a free walk or a story; a page for the place to begin at, a page with the two stories
const TALES = {
  ny: { img: 'anya', t: 'Новогодний вечер', w: '31 декабря · около 40 минут', d: 'К вам едет Аня с открыткой 1961 года. Подготовьте праздник, встретьте её на вокзале и пройдите вдвоём по городу, пока не пробили куранты.' },
  nl: { img: 'nils', t: 'Стоянка два дня', w: '12–14 января · около 40 минут', d: 'Вы Нильс, блогер из Швеции. В поезде перепутали рюкзаки, и ваш паспорт уехал с соседом. Найдите его, пока не ушёл ваш поезд.' } };
export function createTitle({ go, places, place, at, last, was, caps, busy, on, move, stories }) {
  const $ = id => document.getElementById(id), card = $('card'), H = $('pgH'), P = $('pgW'), T = $('pgT'), act = $('act'); let page = 'h', from = null;
  const btn = (t, f, c = '') => { const b = el('button', c); b.type = 'button'; if (t) b.append(t); b.addEventListener('click', f); return b; }, pic = n => { const i = el('img'); i.src = './img/' + n + '.webp'; i.alt = ''; i.decoding = 'async'; return i; };
  const tale = k => stories.find(q => q.k === k), begun = q => q.s.S.i > 0 || q.s.S.sub > 0, start = (q, again) => { if (again) q.s.S.i = q.s.S.sub = 0; go.click(); q.s.begin(true); };
  const show = (p, back) => { page = p; card.dataset.p = $('overlay').dataset.p = p; for (const [k, e] of [['h', H], ['w', P], ['t', T]]) e.classList.toggle('on', k === p); card.scrollTop = 0; const f = p === 'h' && back && from ? from : card.querySelector('.pg.on .pri'); if (f) f.focus({ preventScroll: true }); };
  // ---- home
  const modes = el('div'); modes.id = 'modes'; const mode = (img, t, d, p) => { const b = btn('', () => { from = b; show(p); }), s = el('span'); s.append(el('b', '', t), el('small', '', d)); b.append(pic(img), s); modes.append(b); return b; };
  const m1 = mode('walk', 'Свободная прогулка', 'Весь город открыт сразу: идите, куда хочется', 'w'); mode('tales', 'Истории', 'Два приключения с героями: Аня и Нильс', 't');
  { const s = tale(was), q = s && begun(s) ? s : was !== 'walk' && !last ? stories.find(begun) : null; act.textContent = ''; if (q || last) { const b = btn('Продолжить', () => { if (q) start(q); else { last.go(); go.click(); } }, 'pri'), s1 = el('small'); b.id = 'cont'; if (q) s1.append(TALES[q.k].t + ', шаг ' + (q.s.S.i + 1) + ' из ' + q.n); else s1.append(last.n || 'С прошлого места'); b.append(s1); act.append(b); } else m1.classList.add('pri'); }
  H.append(modes);
  // ---- the head of a page with the way back
  const head = (box, t, d) => { const h = el('div', 'ph1'), b = btn('', () => show('h', true)); b.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>'; b.append(el('span', '', 'Назад')); h.append(b, el('h2', '', t)); box.append(h, el('p', 'ld', d)); };
  // ---- a free walk: the place chosen is seen at once behind the page; the same place once more starts the walk
  head(P, 'Свободная прогулка', 'С какого места начнём? Потом можно попасть куда угодно: на карте, пешком, на машине или на метро.'); const L = el('div'); L.id = 'plc'; L.setAttribute('role', 'radiogroup'); let cur = null;
  const pick = (b, f) => { if (cur === b) { go.click(); return; } cur = b; for (const e of L.children) e.setAttribute('aria-checked', e === b); f(); };
  const spot = (n, f, sm) => { const b = btn(n, () => pick(b, f)); b.setAttribute('role', 'radio'); b.setAttribute('aria-checked', 'false'); if (sm) b.append(el('small', '', sm)); L.append(b); return b; };
  if (last) spot('Где остановились', last.go, last.n); for (const F of places) { const b = spot(F[0], () => at(F)); if (F === place) { cur = b; b.setAttribute('aria-checked', 'true'); } }
  go.textContent = 'Начать прогулку'; go.className = 'pri'; P.append(L, go);
  // ---- the stories
  head(T, 'Истории', 'Прерваться можно в любой момент: история продолжится с того же места.'); const G = el('div'); G.id = 'tales'; T.append(G); let first = true;
  const order = [...stories].sort((a, b) => (begun(b) ? 2 : 0) + (b.s.S.done ? 0 : 1) - (begun(a) ? 2 : 0) - (a.s.S.done ? 0 : 1)), main = order[0];
  for (const q of stories) { const D = TALES[q.k], c = el('article', 'tl'), b = el('div', 'b'), a = el('div', 'a'), S = q.s.S, run = begun(q); b.append(el('small', '', D.w), el('h3', '', D.t), el('p', '', D.d));
    if (run) { const r = el('div', 'pr'), i = el('i'), u = el('u'); u.style.width = Math.max(4, S.i / q.n * 100) + '%'; i.append(u); r.append(i, el('span', '', 'Шаг ' + (S.i + 1) + ' из ' + q.n)); b.append(r); } else if (S.done) b.append(el('div', 'pr ok', '✓ Пройдена'));
    const y = btn(run ? 'Продолжить' : S.done ? 'Пройти ещё раз' : 'Начать', () => start(q), q === main ? 'pri' : 'pri2'); a.append(y); if (run) { let armed = 0; const r = btn('Сначала', () => { if (Date.now() - armed < 5000) { start(q, true); return; } armed = Date.now(); r.textContent = 'Точно сначала?'; setTimeout(() => { r.textContent = 'Сначала'; }, 5000); }); a.append(r); } b.append(a); c.append(pic(D.img), b); G.append(c); }
  // ---- the keys: arrows from button to button, Enter the main thing of the page, Esc back; the buttons of a pad are written below
  { const c = $('ctl'), row = (k, t) => { const s = el('span', 'pdo'); s.append(caps.make(k), t); c.append(s); }; for (const [k, t] of [['@LS', 'идти и рулить'], ['@RS', 'осмотреться'], ['@RT', 'бежать, газ'], ['@A', 'войти, сесть, взять'], ['@ST', 'меню']]) row(k, t); for (const p of [P, T]) { const s = el('p', 'pdo ld'); s.style.margin = '16px 0 0'; s.append('‹@A› выбрать, ‹@B› назад'); p.append(s); } }
  addEventListener('keydown', e => { if (!on() || busy()) return; const a = document.activeElement, free = !a || a === document.body; if (e.code === 'Escape' && page !== 'h') { e.preventDefault(); show('h', true); } else if (e.code === 'Enter' && (free || !/^(BUTTON|A|SELECT)$/.test(a.tagName))) { e.preventDefault(); card.querySelector('.pg.on .pri').click(); } else if (/^Arrow/.test(e.code)) { e.preventDefault(); if (free) card.querySelector('.pg.on .pri').focus(); else move({ ArrowLeft: -1, ArrowRight: 1 }[e.code] || 0, { ArrowUp: -1, ArrowDown: 1 }[e.code] || 0); } });
  return { show, get page() { return page; } };
}
