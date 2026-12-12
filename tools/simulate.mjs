#!/usr/bin/env node
/* Coral Cash — math simulator.
   Reports RTP, hit rate, feature frequency and volatility for the current paytable.
   Usage: node tools/simulate.mjs [spins] [bet] */

import { rng, spinGrid, evaluate, LINE_COUNT } from "../game/js/engine.js";

const spins = Number(process.argv[2] || 200000);
const bet = Number(process.argv[3] || 1);
const totalBet = bet * LINE_COUNT;

const stats = {
  staked: 0, returned: 0, hits: 0, lineHits: 0,
  scatters: 0, bonusTriggers: 0, freeSessions: 0, freeSpinsRun: 0,
  wins: [], best: 0, freeWon: 0,
};

/* Free spins are simulated inline: they stake nothing and carry a multiplier. */
function runFreeSession(rand, first) {
  let spinsLeft = first;
  let done = 0;
  let won = 0;
  stats.freeSessions++;
  while (spinsLeft > 0) {
    spinsLeft--; done++; stats.freeSpinsRun++;
    const grid = spinGrid(rand, true);
    const res = evaluate(grid, totalBet);
    const mult = [1, 2, 3][Math.min(Math.floor(done / 3), 2)];
    const lineWin = res.wins.reduce((a, w) => a + w.pay, 0) * mult;
    const win = lineWin + res.scatterPay;
    won += win;
    stats.returned += win;
    if (win > 0) stats.hits++;
    if (win > stats.best) stats.best = win;
    if (res.scatters >= 3) { spinsLeft += 2; }
  }
  stats.wins.push(won);
  stats.freeWon += won;
}

const rand = rng(0xc0ffee);
const started = Date.now();

for (let i = 0; i < spins; i++) {
  stats.staked += totalBet;
  const grid = spinGrid(rand, false);
  const res = evaluate(grid, totalBet);

  stats.returned += res.total;
  if (res.total > 0) stats.hits++;
  stats.lineHits += res.wins.length;
  if (res.total > stats.best) stats.best = res.total;
  stats.wins.push(res.total);

  if (res.scatters >= 3) { stats.scatters++; runFreeSession(rand, 12); }
  if (grid[0].includes("bonus") && grid[2].includes("bonus") && grid[4].includes("bonus")) {
    stats.bonusTriggers++;
    /* pearl pick: average of one pick from {5,15,60} × total bet */
    stats.returned += (80 / 3) * totalBet;
  }
}

const secs = (Date.now() - started) / 1000;
const rtp = (stats.returned / stats.staked) * 100;
const sorted = stats.wins.slice().sort((a, b) => a - b);
const p = (q) => sorted[Math.min(sorted.length - 1, Math.floor(q * sorted.length))] / totalBet;

console.log(JSON.stringify({
  spins,
  seconds: +secs.toFixed(1),
  spinsPerSec: Math.round(spins / secs),
  rtp: +rtp.toFixed(2),
  hitRate: +(100 * stats.hits / spins).toFixed(2),
  lineHits: +stats.lineHits.toFixed(0),
  scatterTriggers: stats.scatters,
  scatterFreq: +(spins / Math.max(1, stats.scatters)).toFixed(0),
  bonusTriggers: stats.bonusTriggers,
  bonusFreq: +(spins / Math.max(1, stats.bonusTriggers)).toFixed(0),
  freeSessions: stats.freeSessions,
  avgFreeSessionX: +(stats.freeSessions ? stats.freeWon / stats.freeSessions / totalBet : 0).toFixed(2),
  vol: {
    p50: +p(0.5).toFixed(2), p90: +p(0.9).toFixed(2),
    p99: +p(0.99).toFixed(1), p999: +p(0.999).toFixed(1),
    max: +(stats.best / totalBet).toFixed(1),
  },
}, null, 1));
