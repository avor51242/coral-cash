import fs from "node:fs";
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const list = await (await fetch("http://127.0.0.1:18801/json/list")).json();
const page = list.find((t) => t.type === "page");
const ws = new WebSocket(page.webSocketDebuggerUrl);
let id = 0; const pending = new Map(); const errs = [];
ws.onmessage = (e) => {
  const m = JSON.parse(e.data);
  if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
  if (m.method === "Runtime.exceptionThrown") errs.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text);
  if (m.method === "Runtime.consoleAPICalled" && m.params.type === "error") errs.push(m.params.args.map(a=>a.value).join(" "));
};
await new Promise((r) => (ws.onopen = r));
const send = (me, p = {}) => new Promise((res) => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method: me, params: p })); });
const js = async (e) => (await send("Runtime.evaluate", { expression: e, awaitPromise: true, returnByValue: true })).result?.result?.value;
await send("Runtime.enable"); await send("Page.enable");
await send("Emulation.setDeviceMetricsOverride", { width: 430, height: 932, deviceScaleFactor: 2, mobile: true });
await send("Page.navigate", { url: "http://127.0.0.1:8099/" });
await sleep(1600);

const out = {};
// force a scatter-rich free session by seeding the engine via buy bonus
out.buy = await js(`(() => { const b = document.querySelector('#buy'); b.click(); return { fs: document.querySelector('#ribbon').className, spin: document.querySelector('#spin').textContent }; })()`);
await sleep(400);
for (let i = 0; i < 14; i++) { await js("document.querySelector('#spin').click()"); await sleep(1250); }
out.freeState = await js(`({
  ribbon: document.querySelector('#ribbon').textContent,
  ribbonOn: document.querySelector('#ribbon').classList.contains('on'),
  spinLabel: document.querySelector('#spin').textContent,
  balance: document.querySelector('#balance').textContent,
  win: document.querySelector('#win').textContent,
  mult: [...document.querySelectorAll('.mult')].map(m => m.className)
})`);

// paytable + picker behaviour
await js("document.querySelector('[data-open=paytable]').click()");
await sleep(400);
out.paytable = await js(`({ open: !!document.querySelector('#paytable.on'), rows: document.querySelectorAll('#paytable tr').length, imgs: [...document.querySelectorAll('#paytable img')].filter(i=>i.naturalWidth>0).length })`);
await js("document.querySelector('#paytable [data-close]').click()");
await sleep(300);
out.closed = await js("!document.querySelector('.panel.on')");

// bet stepper
const before = await js("document.querySelector('#bet').textContent");
await js("document.querySelector('#bet-up').click()");
const after = await js("document.querySelector('#bet').textContent");
out.betStep = { before, after };

out.errors = errs;
const shot = await send("Page.captureScreenshot", { format: "png" });
fs.writeFileSync("/tmp/g3.png", Buffer.from(shot.result.data, "base64"));
console.log(JSON.stringify(out, null, 1));
ws.close(); process.exit(0);
