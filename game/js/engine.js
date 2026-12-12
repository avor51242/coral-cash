/* Coral Cash — slot engine
   Deterministic seeded PRNG so a spin can be replayed from seed + bet.
   Medium volatility, 5x3, 20 fixed lines, RTP tuned by SIMULATE. */

export const REELS = 5;
export const ROWS = 3;

export const SYMBOLS = {
  tiki: { pay: [0, 0, 0, 3.92, 21.59, 127.58], tier: "high" },
  chest: { pay: [0, 0, 0, 2.55, 13.74, 78.51], tier: "high" },
  clam: { pay: [0, 0, 0, 1.86, 9.81, 53.98], tier: "high" },
  angler: { pay: [0, 0, 0, 1.47, 7.85, 41.22], tier: "high" },
  seahorse: { pay: [0, 0, 0, 1.08, 5.4, 29.44], tier: "high" },
  starfish: { pay: [0, 0, 0, 0.79, 3.53, 17.67], tier: "mid" },
  A: { pay: [0, 0, 0, 0.42, 1.52, 6.48], tier: "low" },
  K: { pay: [0, 0, 0, 0.42, 1.52, 6.48], tier: "low" },
  Q: { pay: [0, 0, 0, 0.42, 1.52, 6.48], tier: "low" },
  J: { pay: [0, 0, 0, 0.42, 1.52, 6.48], tier: "low" },
  10: { pay: [0, 0, 0, 0.42, 1.52, 6.48], tier: "low" },
  wild: { tier: "special", wild: true, pay: [0, 0, 0, 0, 0, 0] },
  scatter: { tier: "special", scatter: true, pay: [0, 0, 0, 2.94, 8.83, 44.16] },
  bonus: { tier: "special", bonus: true, pay: [0, 0, 0, 0, 0, 0] },
};

export const LINES = (() => {
  const rows = [
    [1, 1, 1, 1, 1], [0, 0, 0, 0, 0], [2, 2, 2, 2, 2],
    [0, 1, 2, 1, 0], [2, 1, 0, 1, 2], [1, 0, 1, 2, 1],
    [1, 2, 1, 0, 1], [0, 0, 1, 2, 2], [2, 2, 1, 0, 0],
    [1, 0, 0, 0, 1], [1, 2, 2, 2, 1], [0, 1, 0, 1, 0],
    [2, 1, 2, 1, 2], [1, 1, 0, 1, 1], [1, 1, 2, 1, 1],
    [0, 1, 1, 1, 0], [2, 1, 1, 1, 2], [0, 2, 0, 2, 0],
    [2, 0, 2, 0, 2], [0, 0, 2, 0, 0],
  ];
  return rows.map((r, i) => ({ id: i + 1, rows: r }));
})();

/* Reel strips. Wilds appear on 2/3/4, scatter on all, bonus on 1/3/5 only. */
const BASE = {
  0: { tiki: 3, chest: 4, clam: 4, angler: 5, seahorse: 5, starfish: 6, A: 9, K: 9, Q: 9, J: 9, 10: 9, wild: 0, scatter: 2, bonus: 3 },
  1: { tiki: 3, chest: 4, clam: 4, angler: 5, seahorse: 5, starfish: 6, A: 9, K: 9, Q: 9, J: 9, 10: 9, wild: 5, scatter: 1, bonus: 0 },
  2: { tiki: 3, chest: 4, clam: 4, angler: 5, seahorse: 5, starfish: 6, A: 9, K: 9, Q: 9, J: 9, 10: 9, wild: 6, scatter: 1, bonus: 3 },
  3: { tiki: 3, chest: 4, clam: 4, angler: 5, seahorse: 5, starfish: 6, A: 9, K: 9, Q: 9, J: 9, 10: 9, wild: 5, scatter: 1, bonus: 0 },
  4: { tiki: 3, chest: 4, clam: 4, angler: 5, seahorse: 5, starfish: 6, A: 9, K: 9, Q: 9, J: 9, 10: 9, wild: 0, scatter: 2, bonus: 3 },
};

/* Free spins: wilds get heavier, low symbols thin out. */
const FREE = {
  0: { tiki: 3, chest: 4, clam: 4, angler: 6, seahorse: 6, starfish: 6, A: 6, K: 6, Q: 6, J: 6, 10: 6, wild: 0, scatter: 2, bonus: 0 },
  1: { tiki: 3, chest: 4, clam: 4, angler: 6, seahorse: 6, starfish: 6, A: 6, K: 6, Q: 6, J: 6, 10: 6, wild: 8, scatter: 1, bonus: 0 },
  2: { tiki: 3, chest: 4, clam: 4, angler: 6, seahorse: 6, starfish: 6, A: 6, K: 6, Q: 6, J: 6, 10: 6, wild: 10, scatter: 1, bonus: 0 },
  3: { tiki: 3, chest: 4, clam: 4, angler: 6, seahorse: 6, starfish: 6, A: 6, K: 6, Q: 6, J: 6, 10: 6, wild: 8, scatter: 1, bonus: 0 },
  4: { tiki: 3, chest: 4, clam: 4, angler: 6, seahorse: 6, starfish: 6, A: 6, K: 6, Q: 6, J: 6, 10: 6, wild: 0, scatter: 2, bonus: 0 },
};

export const LINE_COUNT = LINES.length;
export const LINE_BET_UNITS = 1;

/* Weights are normalised to a target strip length so 3-of-a-kind lands at a
   playable frequency; raw weights stay readable as relative odds. */
const STRIP_TARGET = 34;

export function buildStrips(free = false) {
  const table = free ? FREE : BASE;
  return Object.entries(table).map(([, weight]) => {
    const total = Object.values(weight).reduce((a, n) => a + n, 0);
    const scale = STRIP_TARGET / total;
    const strip = [];
    for (const [sym, n] of Object.entries(weight)) {
      const count = Math.max(1, Math.round(n * scale));
      for (let i = 0; i < count; i++) strip.push(sym);
    }
    /* shuffle so identical symbols aren't adjacent in fixed runs */
    for (let i = strip.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [strip[i], strip[j]] = [strip[j], strip[i]];
    }
    return strip;
  });
}

/* mulberry32 */
export function rng(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

export function spinGrid(rand, free = false) {
  const strips = buildStrips(free);
  const grid = [];
  for (let r = 0; r < REELS; r++) {
    const strip = strips[r];
    const start = Math.floor(rand() * strip.length);
    const col = [];
    for (let row = 0; row < ROWS; row++) col.push(strip[(start + row) % strip.length]);
    grid.push(col);
  }
  return grid;
}

/* Evaluate one line. Wilds substitute; scatter pays anywhere.
   Pay values in SYMBOLS are multiples of TOTAL bet (20 lines), matching the paytable design. */
function evalLine(syms, totalBet) {
  const first = syms[0] === "wild" ? syms.find((s) => s !== "wild") : syms[0];
  if (!first || first === "scatter" || first === "bonus") return null;
  let run = 0;
  for (const s of syms) {
    if (s === first || s === "wild") run++;
    else break;
  }
  if (run < 3) return null;
  const pay = (SYMBOLS[first].pay[run] || 0) * totalBet;
  return pay > 0 ? { sym: first, run, pay } : null;
}

export function evaluate(grid, totalBet) {
  const wins = [];
  for (const line of LINES) {
    const syms = line.rows.map((row, reel) => grid[reel][row]);
    const win = evalLine(syms, totalBet);
    if (win) wins.push({ line: line.id, rows: line.rows, ...win });
  }

  const flat = grid.flat();
  const scatters = flat.filter((s) => s === "scatter").length;
  const bonus = grid[2].filter((s) => s === "bonus").length +
                grid[0].filter((s) => s === "bonus").length +
                grid[4].filter((s) => s === "bonus").length;

  let total = wins.reduce((a, w) => a + w.pay, 0);
  let scatterPay = 0;
  if (scatters >= 3) {
    scatterPay = SYMBOLS.scatter.pay[Math.min(scatters, 5)] * totalBet;
    total += scatterPay;
  }

  return { wins, total, scatters, bonus, scatterPay, freeSpins: scatters >= 3 ? 12 : 0 };
}

/* Buy-bonus pricing and free-spin multipliers. */
export const BUY_COST_X = 100;
export const MULTIPLIER_STEPS = [1, 2, 3];

export function multiplierFor(spinsDone) {
  return MULTIPLIER_STEPS[Math.min(Math.floor(spinsDone / 3), MULTIPLIER_STEPS.length - 1)];
}
