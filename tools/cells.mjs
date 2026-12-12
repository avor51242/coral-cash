import fs from "node:fs";
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const list = await (await fetch("http://127.0.0.1:18801/json/list")).json();
const page = list.find((t) => t.type === "page");
const ws = new WebSocket(page.webSocketDebuggerUrl);
let id = 0; const pending = new Map();
ws.onmessage = (e) => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } };
await new Promise((r) => (ws.onopen = r));
const send = (m, p = {}) => new Promise((res) => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method: m, params: p })); });
await send("Runtime.enable"); await send("Page.enable");
await send("Emulation.setDeviceMetricsOverride", { width: 430, height: 932, deviceScaleFactor: 2, mobile: true });
await send("Page.navigate", { url: "http://127.0.0.1:8099/" });
await sleep(1500);
const r = await send("Runtime.evaluate", { expression: `(() => {
  const out = [];
  document.querySelectorAll('.reel').forEach((reel, ri) => {
    const rb = reel.getBoundingClientRect();
    const cells = [...reel.querySelectorAll('.cell')].map(c => {
      const b = c.getBoundingClientRect();
      const img = c.querySelector('img');
      const vis = b.bottom > rb.top && b.top < rb.bottom;
      return { top:+b.top.toFixed(0), h:+b.height.toFixed(0), vis, src: img?.getAttribute('src'), nat: img?.naturalWidth ?? 0 };
    });
    out.push({ ri, rb:{top:+rb.top.toFixed(0),h:+rb.height.toFixed(0)}, total: cells.length, visible: cells.filter(c=>c.vis).length, cells: cells.slice(-4) });
  });
  return out;
})()`, returnByValue: true });
console.log(JSON.stringify(r.result.result.value, null, 1));
ws.close(); process.exit(0);
