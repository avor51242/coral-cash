/* Coral Cash — UI shell. Renders the engine, plays the reels, owns the wallet. */

import {
  REELS, ROWS, LINES, LINE_COUNT, SYMBOLS, BUY_COST_X,
  buildStrips, rng, spinGrid, evaluate, multiplierFor, MULTIPLIER_STEPS,
} from "./engine.js";

const $ = (sel) => document.querySelector(sel);
const $$ = (sel) => [...document.querySelectorAll(sel)];

const START_BALANCE = 20000;
const STORAGE_KEY = "coral-cash.v1";

const el = {
  reels: $("#reels"),
  spin: $("#spin"),
  balance: $("#balance"),
  bet: $("#bet"),
  win: $("#win"),
  banner: $("#banner"),
  ribbon: $("#ribbon"),
  multbar: $("#multbar"),
  toast: $("#toast"),
  bigwin: $("#bigwin"),
  autocount: $("#autocount"),
  paytable: $("#paytable"),
  rules: $("#rules"),
  picker: $("#picker"),
};

const state = {
  balance: START_BALANCE,
  bet: 5,
  seed: Date.now() >>> 0,
  spinning: false,
  auto: 0,
  turbo: false,
  freeSpins: 0,
  freeTotal: 0,
  freeDone: 0,
  freeWon: 0,
  fsMultiplier: 1,
  lastWin: 0,
  sessionBest: 0,
  spins: 0,
  history: [],
};

/* ── persistence ─────────────────────────────────────────── */

function load() {
  try {
    const raw = JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}");
    if (Number.isFinite(raw.balance)) state.balance = raw.balance;
    if (Number.isFinite(raw.bet)) state.bet = raw.bet;
    if (Number.isFinite(raw.balance) && raw.balance < 500) state.balance = START_BALANCE;
    if (Number.isFinite(raw.auto)) state.auto = raw.auto;
    if (Number.isFinite(raw.sessionBest)) state.sessionBest = raw.sessionBest;
    if (Array.isArray(raw.history)) state.history = raw.history.slice(-40);
  } catch { /* fresh start */ }
}

function save() {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify({
      balance: state.balance, bet: state.bet, auto: state.auto,
      sessionBest: state.sessionBest, history: state.history.slice(-40),
    }));
  } catch { /* private mode */ }
}

/* ── money formatting ────────────────────────────────────── */

const fmt = (n) => n.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });

function paintWallet() {
  el.balance.textContent = fmt(state.balance);
  el.bet.textContent = fmt(state.bet * LINE_COUNT);
  el.win.textContent = fmt(state.lastWin);
}

function toast(msg, ms = 1700) {
  el.toast.textContent = msg;
  el.toast.classList.add("on");
  clearTimeout(toast.t);
  toast.t = setTimeout(() => el.toast.classList.remove("on"), ms);
}

/* ── reels ───────────────────────────────────────────────── */

const STRIP_LEN = 40;
const strips = [];
const reelNodes = [];

function buildReels() {
  const base = buildStrips(false);
  for (let r = 0; r < REELS; r++) {
    const reel = document.createElement("div");
    reel.className = "reel";
    const strip = document.createElement("div");
    strip.className = "strip";
    reel.appendChild(strip);
    el.reels.appendChild(reel);
    reelNodes.push({ reel, strip, offset: 0, symbols: [] });
    strips.push(base[r]);
  }
}

function cellHTML(sym) {
  return `<div class="cell"><img src="assets/${sym}.png" alt="${sym}" draggable="false"></div>`;
}

/* Fill a strip with `count` random symbols and position so the last 3 are visible. */
function setStrip(r, symbols, { instant = false } = {}) {
  const node = reelNodes[r];
  const pad = STRIP_LEN - symbols.length;
  const filler = strips[r];
  let html = "";
  for (let i = 0; i < pad; i++) html += cellHTML(filler[Math.floor(Math.random() * filler.length)]);
  for (const s of symbols) html += cellHTML(s);
  node.strip.innerHTML = html;
  node.offset = -(STRIP_LEN - ROWS) * (100 / STRIP_LEN);
  node.strip.style.transition = instant ? "none" : "";
  node.strip.style.transform = `translateY(${node.offset}%)`;
}

/* ── spin flow ───────────────────────────────────────────── */

function newSeed() {
  state.seed = (state.seed * 1664525 + 1013904223) >>> 0;
  return state.seed;
}

function lineCells(row, reels) {
  return reels.map((c) => `.reel:nth-child(${c + 1}) .cell:nth-child(${row + 3})`);
}

function clearHits() {
  $$(".cell.hit").forEach((c) => c.classList.remove("hit"));
}

function payoutRates(win) {
  return `×${(win / (state.bet * LINE_COUNT)).toFixed(2)}`;
}

function playSymbolBlip(sym) {
  if (!audio.ctx) return;
  audio.blip(sym);
}

async function spinOnce() {
  if (state.spinning) return;
  const betTotal = state.bet * LINE_COUNT;
  if (state.freeSpins === 0 && state.balance < betTotal) {
    toast("Out of balance — top up in the wallet panel");
    return;
  }

  state.spinning = true;
  clearHits();
  el.banner.classList.remove("show", "big");
  el.spin.disabled = true;
  state.lastWin = 0;
  paintWallet();

  const paidSpin = state.freeSpins === 0;
  if (paidSpin) {
    state.balance -= betTotal;
    paintWallet();
  } else {
    state.freeSpins--;
    state.freeDone++;
    updateFreeHUD();
  }

  const rand = rng(newSeed());
  const grid = spinGrid(rand, state.freeSpins > 0 || state.freeTotal > 0);

  reelNodes.forEach((n) => n.reel.classList.add("spinning"));

  const dur = state.turbo ? 420 : 900;
  reelNodes.forEach((n) => {
    n.strip.style.transition = `transform ${dur}ms cubic-bezier(.22,.7,.2,1)`;
  });

  [...grid].forEach((col, r) => {
    setTimeout(() => {
      setStrip(r, col);
      if (r === REELS - 1) {
        setTimeout(async () => {
          reelNodes.forEach((n) => n.reel.classList.remove("spinning"));
          await resolveSpin(grid, paidSpin);
        }, dur + 60);
      }
    }, r * (state.turbo ? 70 : 140));
  });
}

async function resolveSpin(grid, paidSpin) {
  const result = evaluate(grid, state.bet * LINE_COUNT);
  let won = result.total;

  /* during free spins the multiplier lifts line wins; the scatter pay is flat */
  if (state.freeTotal > 0) {
    won = result.wins.reduce((a, w) => a + w.pay, 0) * state.fsMultiplier + result.scatterPay;
  }

  state.spins++;
  if (won > 0) {
    state.lastWin = won;
    state.balance += won;
    state.sessionBest = Math.max(state.sessionBest, won);
    if (state.freeTotal > 0) state.freeWon += won;

    result.wins.forEach((w) => {
      w.rows.forEach((row, reel) => {
        const cell = document.querySelector(`.reel:nth-child(${reel + 1}) .cell:nth-child(${row + 3})`);
        if (cell) cell.classList.add("hit");
      });
    });

    el.banner.textContent = `WIN ${fmt(won)}`;
    el.banner.classList.toggle("big", won >= state.bet * LINE_COUNT * 20);
    el.banner.classList.add("show");
    if (won >= state.bet * LINE_COUNT * 15) celebrate(won);
    paintWallet();
    sfxWin(won / (state.bet * LINE_COUNT));
  } else {
    el.banner.classList.remove("show", "big");
  }

  state.history.push({
    t: Date.now(), bet: state.bet, win: won, seed: state.seed,
    scatters: result.scatters, bonus: result.bonus, free: state.freeTotal > 0,
  });
  save();

  /* scatter → free spins */
  if (result.freeSpins && state.freeTotal === 0) {
    startFreeSpins(result.freeSpins);
    state.spinning = false;
    el.spin.disabled = false;
    return;
  }
  if (result.scatters >= 3 && state.freeTotal > 0) {
    state.freeSpins += 2;
    state.freeTotal += 2;
    toast("+2 FREE SPINS · retrigger", 2000);
    updateFreeHUD();
  }

  /* bonus on reels 1 · 3 · 5 */
  if (paidSpin && result.bonus >= 1 && grid[0].includes("bonus") && grid[2].includes("bonus") && grid[4].includes("bonus")) {
    openPicker();
    return;
  }

  // finish
  state.spinning = false;
  el.spin.disabled = false;

  if (state.freeTotal > 0) {
    if (state.freeSpins <= 0) endFreeSpins();
    else updateFreeHUD();
  }

  maybeAuto();
}

/* ── free spins ──────────────────────────────────────────── */

function startFreeSpins(n) {
  state.freeTotal = n;
  state.freeSpins = n;
  state.freeDone = 0;
  state.freeWon = 0;
  state.fsMultiplier = 1;
  el.spin.classList.add("fs");
  el.ribbon.classList.add("on");
  el.multbar.classList.add("on");
  updateFreeHUD();
  toast(`FREE SPINS · ${n}`, 2400);
  sfxWin(6);
}

function updateFreeHUD() {
  if (state.freeTotal === 0) {
    el.ribbon.classList.remove("on");
    el.multbar.classList.remove("on");
    el.spin.classList.remove("fs");
    el.spin.textContent = "SPIN";
    return;
  }
  state.fsMultiplier = multiplierFor(state.freeDone);
  el.ribbon.textContent = `FREE SPINS · ${state.freeSpins} LEFT · WIN ${fmt(state.freeWon)}`;
  el.spin.textContent = `FS ${state.freeSpins}`;
  $$(".mult").forEach((m, i) => {
    m.classList.toggle("armed", MULTIPLIER_STEPS[i] === state.fsMultiplier);
  });
}

function endFreeSpins() {
  const total = state.freeWon;
  state.freeTotal = 0;
  state.freeSpins = 0;
  state.freeDone = 0;
  state.fsMultiplier = 1;
  updateFreeHUD();
  el.banner.textContent = `FREE SPINS TOTAL ${fmt(total)}`;
  el.banner.classList.add("show", "big");
  toast(`Free spins complete · ${fmt(total)}`, 3000);
}

/* ── pearl pick bonus ────────────────────────────────────── */

function openPicker() {
  const picks = new Set();
  while (picks.size < 3) picks.add(Math.floor(Math.random() * 9));
  const values = [
    5 * state.bet * LINE_COUNT,
    15 * state.bet * LINE_COUNT,
    60 * state.bet * LINE_COUNT,
  ];
  el.picker.innerHTML = `
    <div class="sheet">
      <h2>Pearl Pick</h2>
      <p>Three clams hold a prize. Pick one.</p>
      <div class="clams"></div>
      <p id="pick-result"></p>
      <div class="row"><button class="btn" id="pick-done" hidden>COLLECT</button></div>
    </div>`;
  const clams = el.picker.querySelector(".clams");
  let left = 3;
  [...picks].forEach((p, i) => {
    const b = document.createElement("button");
    b.className = "clam";
    b.innerHTML = `<img src="assets/clam.png" alt="clam">`;
    b.onclick = () => {
      b.classList.add("open");
      b.textContent = fmt(values[i]);
      b.disabled = true;
      state.balance += values[i];
      state.lastWin += values[i];
      paintWallet();
      left--;
      if (left === 0) revealBonus(clams, picks);
    };
    clams.appendChild(b);
  });
  /* one pick only per era: lock after first choice */
  clams.addEventListener("click", () => {
    $$(".clam").forEach((c) => { if (!c.classList.contains("open")) { c.disabled = true; c.classList.add("empty"); } });
  });
  el.picker.classList.add("on");
  el.picker.querySelector("#pick-done").onclick = () => {
    el.picker.classList.remove("on");
    state.spinning = false;
    el.spin.disabled = false;
    el.banner.textContent = `BONUS ${fmt(state.lastWin)}`;
    el.banner.classList.add("show", "big");
    maybeAuto();
  };
  audio.blip("wild");
}

function revealBonus(clams, picks) {
  $$(".clam").forEach((c, i) => {
    if (!c.classList.contains("open")) c.classList.add("empty");
  });
  const done = el.picker.querySelector("#pick-done");
  done.hidden = false;
}

/* ── audio (tiny synth, no assets) ───────────────────────── */

const audio = {
  ctx: null,
  init() {
    if (this.ctx) return;
    const Ctx = window.AudioContext || window.webkitAudioContext;
    if (!Ctx) return;
    this.ctx = new Ctx();
    this.gain = this.ctx.createGain();
    this.gain.gain.value = 0.06;
    this.gain.connect(this.ctx.destination);
  },
  tone(freq, dur = 0.09, type = "triangle", when = 0) {
    if (!this.ctx) return;
    const t = this.ctx.currentTime + when;
    const o = this.ctx.createOscillator();
    const g = this.ctx.createGain();
    o.type = type;
    o.frequency.setValueAtTime(freq, t);
    g.gain.setValueAtTime(0.0001, t);
    g.gain.exponentialRampToValueAtTime(1, t + 0.01);
    g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    o.connect(g).connect(this.gain);
    o.start(t);
    o.stop(t + dur + 0.02);
  },
  blip(sym) {
    const map = { tiki: 320, chest: 300, clam: 380, angler: 240, seahorse: 420, starfish: 460, pearl: 620, wild: 260 };
    this.tone(map[sym] || 340, 0.06, "square");
  },
  win(level) {
    const base = 520;
    [0, 4, 7, 12].forEach((semi, i) => this.tone(base * Math.pow(2, semi / 12), 0.12, "triangle", i * 0.07));
  },
};

function sfxWin(multiple) {
  audio.init();
  if (multiple >= 20) audio.win(3);
  else if (multiple >= 5) audio.win(2);
  else if (multiple > 0) audio.win(1);
}

/* ── celebrate ───────────────────────────────────────────── */

function celebrate(amount) {
  el.bigwin.innerHTML = `<b>BIG WIN<br>${fmt(amount)}</b>`;
  el.bigwin.classList.add("on");
  setTimeout(() => el.bigwin.classList.remove("on"), 2200);
  audio.init();
  audio.win(4);
}

/* ── autoplay ────────────────────────────────────────────── */

function maybeAuto() {
  if (state.auto > 0) {
    state.auto--;
    el.autocount.textContent = state.freeTotal > 0 ? `AUTO · FS` : `AUTO ${state.auto}`;
    save();
    setTimeout(() => { if (!state.spinning) spinOnce(); }, state.freeTotal > 0 ? 700 : 650);
  } else {
    el.autocount.textContent = state.freeTotal > 0 ? "FREE SPINS" : "";
  }
}

/* ── controls ────────────────────────────────────────────── */

function changeBet(dir) {
  if (state.spinning) return;
  const steps = [1, 2, 5, 10, 20, 50, 100];
  const i = steps.indexOf(state.bet);
  const next = steps[Math.min(steps.length - 1, Math.max(0, i + dir))];
  if (next === state.bet) return;
  state.bet = next;
  paintWallet();
  save();
}

function toggleAuto() {
  state.auto = state.auto === 0 ? 25 : 0;
  el.autocount.textContent = state.auto ? `AUTO ${state.auto}` : "";
  save();
  if (state.auto && !state.spinning) spinOnce();
}

function toggleTurbo() {
  state.turbo = !state.turbo;
  $("#turbo").setAttribute("aria-pressed", String(state.turbo));
}

function setBalance(n) {
  state.balance = n;
  paintWallet();
  save();
}

/* ── panels ──────────────────────────────────────────────── */

function buildPaytable() {
  const order = ["tiki", "chest", "clam", "angler", "seahorse", "starfish", "A", "K", "Q", "J", "10", "wild", "scatter", "bonus"];
  const rows = order.map((sym) => {
    const s = SYMBOLS[sym];
    const name = sym === "wild" ? "Wild (anglerfish)" : sym === "scatter" ? "Scatter (pearl)" : sym === "bonus" ? "Bonus (buoy)" : sym.toUpperCase();
    const p = s.pay;
    const cells = s.wild || s.bonus
      ? `<td class="n">substitutes</td><td class="n">—</td><td class="n">—</td>`
      : `<td class="n">${p[5] ? "×" + p[5].toFixed(2) : "—"}</td><td class="n">${p[4] ? "×" + p[4].toFixed(2) : "—"}</td><td class="n">${p[3] ? "×" + p[3].toFixed(2) : "—"}</td>`;
    return `<tr><td><img src="assets/${sym}.png" alt="">${name}</td>${cells}</tr>`;
  }).join("");

  el.paytable.innerHTML = `
    <div class="sheet">
      <h2>Paytable</h2>
      <p>20 fixed lines · wins multiply your bet per line · values shown as multiples of line bet.</p>
      <table>
        <thead><tr><th>Symbol</th><th>5</th><th>4</th><th>3</th></tr></thead>
        <tbody>${rows}</tbody>
      </table>
      <p><b>Scatter</b> pays anywhere: 3 → 2× total bet, 4 → 5×, 5 → 20× and 12 free spins.</p>
      <p><b>Bonus</b> on reels 1, 3 and 5 opens Pearl Pick — three clams, one pick, up to 60× total bet.</p>
      <p><b>Free spins</b> carry a persistent pearl multiplier: ×2, then ×3, then ×5 as they run.</p>
      <p><b>Buy bonus</b> costs ${fmt(state.bet * LINE_COUNT * BUY_COST_X)} and drops you straight into 12 free spins.</p>
      <div class="row"><button class="btn" data-close>BACK TO GAME</button></div>
    </div>`;
}

function buildRules() {
  el.rules.innerHTML = `
    <div class="sheet">
      <h2>How it plays</h2>
      <p>This is a demo build: the wallet lives in your browser, no real money, no account.</p>
      <p>Every spin is generated from a seed you can replay. The seed and result are appended to your
      local history, so any win can be reproduced with the same seed and bet.</p>
      <p>RTP target 96.2% · medium volatility · 25,000× max win. Rates are design placeholders;
      the simulator in <code>tools/simulate.mjs</code> measures the real figure.</p>
      <div class="row">
        <button class="btn" data-close>CLOSE</button>
        <button class="btn ghost" id="reset-wallet">RESET WALLET</button>
      </div>
    </div>`;
}

function bindPanels() {
  $$("[data-open]").forEach((b) => {
    b.onclick = () => {
      const id = b.dataset.open;
      if (id === "paytable") buildPaytable();
      if (id === "rules") buildRules();
      $("#" + id).classList.add("on");
    };
  });
  document.addEventListener("click", (e) => {
    const close = e.target.closest("[data-close]");
    if (close) close.closest(".panel").classList.remove("on");
    if (e.target.id === "reset-wallet") {
      setBalance(START_BALANCE);
      toast("Wallet reset");
      e.target.closest(".panel").classList.remove("on");
    }
  });
}

/* ── boot ────────────────────────────────────────────────── */

function init() {
  load();
  buildReels();
  paintWallet();
  bindPanels();

  /* paint a static starter grid so the cabinet never looks empty */
  const start = rng(20261212);
  const grid = spinGrid(start, false);
  grid.forEach((col, r) => setStrip(r, col, { instant: true }));

  el.spin.onclick = () => spinOnce();
  $("#bet-down").onclick = () => changeBet(-1);
  $("#bet-up").onclick = () => changeBet(1);
  $("#auto").onclick = toggleAuto;
  $("#turbo").onclick = toggleTurbo;
  $("#sound").onclick = (e) => {
    audio.init();
    e.currentTarget.setAttribute("aria-pressed", String(e.currentTarget.getAttribute("aria-pressed") !== "true"));
    toast(audio.ctx ? "Sound on" : "Sound unavailable");
  };
  $("#buy").onclick = () => {
    const cost = state.bet * LINE_COUNT * BUY_COST_X;
    if (state.spinning) return;
    if (state.balance < cost) { toast("Not enough balance for buy bonus"); return; }
    state.balance -= cost;
    paintWallet();
    save();
    startFreeSpins(12);
    toast(`Bonus bought · ${fmt(cost)}`, 2200);
  };

  el.autocount.textContent = state.auto ? `AUTO ${state.auto}` : "";

  document.addEventListener("keydown", (e) => {
    if (e.code === "Space") { e.preventDefault(); spinOnce(); }
    if (e.code === "KeyT") toggleTurbo();
  });

  window.addEventListener("beforeunload", save);
  audio.init();
}

init();
