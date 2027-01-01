// The money of the game, all of it in one place. The measure is the time of the player, not the price lists of the real town: a plain minute of work brings about 120 roubles after petrol
// (an order of the game is a ride of 3.2 km and 7 minutes, or a walk of 1.4 km and 10 minutes), and everything one can spend on is set against that. tests/economy.mjs prints the table and checks it.
export const RANK = [['Стажёр', 0, 1], ['Опытный', 4, 1.1], ['Мастер', 12, 1.25], ['Легенда города', 30, 1.4]];
// what the work pays
export const taxiPay = m => 300 + m * 0.19, foodPay = m => 350 + m * 0.42, FOOD_TIP = [70, 150], stopPay = (near, early) => 90 + 50 * near + (early ? 40 : 0);   // near 0…1: how close to the shelter the bus has stopped
export const TIP = [0.2, 0.08];                                   // a smooth ride in time, a smooth one that was late
export const streak = n => 1 + Math.min(5, n) * 0.05;              // rides in a row without a scratch: up to a quarter more
// what a car is good for: [class, pay of a taxi, pay of a courier who drives]. By the numbers of the cars in index.html
const CLASS = { 2: ['Комфорт', 1.25, 1], 11: ['Бизнес', 1.35, 1], 4: ['Грузовой', 1, 1.5], 13: ['Грузовой', 1, 1.35], 9: ['Вездеход', 1, 1.15], 8: ['Эконом', 0.9, 1], 12: ['Эконом', 0.9, 1.1], 10: ['Эконом', 0.95, 1] };
export const carClass = v => CLASS[v] || ['Стандарт', 1, 1];
// the price of a repair: by parts, and never more than an hour of work. A light knock costs half a ride, a heavy blow two or three
const REP = { 8: 0.7, 12: 0.7, 10: 0.8, 1: 0.9, 0: 0.9, 9: 0.9, 13: 0.9, 4: 1.1, 2: 1.3, 11: 1.5 }, r50 = v => Math.round(v / 50) * 50;
export function repair(D) { if (!D || !D.hits.length) return { sum: 0, L: [] }; const k = REP[D.v] || 1; let m = 0, s = 0; for (const q of D.hits) if (q.k === 's') s += 80; else m += 130 + q.d * 2600; const n = a => a.reduce((x, v) => x + (v ? 1 : 0), 0);
  const L = [[['Кузов', 'Bodywork'], Math.min(2100, m)], [['Краска', 'Paint'], Math.min(400, s)], [['Фары', 'Lamps'], n(D.lamp) * 350], [['Стёкла', 'Windows'], n(D.pane) * 450], [['Бамперы', 'Bumpers'], (D.bump[0] + D.bump[1]) * 250]].map(([t, v]) => [t, r50(v * k)]).filter(q => q[1]); return { sum: L.reduce((a, q) => a + q[1], 0), L }; }
export const DEBT = 0.3;                                           // the share of every pay that goes to the car service while something is owed
export const MEND = 400;                                         // from what damage on the navigator offers the way to a car service
export const FINE = { left: 1500, petrol: 700, red: 150 }, HELP = 1000;
export const FUEL = { m: 4e-4, s: 8e-4, cap: 60, start: 24 };      // litres a metre (at an even 50 km/h) and a second of the idle motor: a tank for some 150 km
export const SHOT = 300, EVENT = 2, AWARD = 2;                     // a picture for the album; how much more than written there the incidents and the awards of the diary bring
