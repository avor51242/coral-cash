import fs from "node:fs";
const CDP_HTTP = "http://127.0.0.1:18801";
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const list = await (await fetch(`${CDP_HTTP}/json/list`)).json();
const page = list.find((t) => t.type === "page");
const ws = new WebSocket(page.webSocketDebuggerUrl);
let id = 0; const pending = new Map();
ws.onmessage = (e) => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } };
await new Promise((r) => (ws.onopen = r));
const send = (method, params = {}) => new Promise((res) => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params })); });
await send("Runtime.enable"); await send("Page.enable");
await send("Emulation.setDeviceMetricsOverride", { width: 430, height: 932, deviceScaleFactor: 2, mobile: true });
await send("Page.navigate", { url: "http://127.0.0.1:8099/" });
await sleep(1800);
await send("Runtime.evaluate", { expression: "document.querySelector('#spin').click()" });
await sleep(2600);
const r = await send("Runtime.evaluate", {
  expression: `(() => {
    const q = (s) => { const e = document.querySelector(s); if (!e) return null; const b = e.getBoundingClientRect(); return {x:+b.x.toFixed(1),y:+b.y.toFixed(1),w:+b.width.toFixed(1),h:+b.height.toFixed(1)}; };
    return { cabinet:q('#cabinet'), logo:q('#logo'), topbar:q('#topbar'), reels:q('#reels'), banner:q('#banner'),
             controls:q('#controls'), dock:q('#dock'), frame:q('#frame-art'), vw: innerWidth, vh: innerHeight,
             bodyH: document.body.scrollHeight, spin:q('#spin'), bal: document.querySelector('#balance').textContent };
  })()`, returnByValue: true });
console.log(JSON.stringify(r.result.result.value, null, 1));
const shot = await send("Page.captureScreenshot", { format: "png" });
fs.writeFileSync("/tmp/g2.png", Buffer.from(shot.result.data, "base64"));
ws.close(); process.exit(0);
