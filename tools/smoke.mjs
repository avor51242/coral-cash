// Browser smoke test for the Coral Cash build. Uses CDP directly, no deps.
import fs from "node:fs";
const CDP_HTTP = process.env.CDP_HTTP || "http://127.0.0.1:18801";
const URL = process.argv[2] || "http://127.0.0.1:8099/";
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function tabs() {
  const r = await fetch(`${CDP_HTTP}/json/list`);
  return r.json();
}

async function main() {
  let list = await tabs();
  let page = list.find((t) => t.type === "page");
  if (!page) throw new Error("no page target");

  const ws = new WebSocket(page.webSocketDebuggerUrl);
  let id = 0;
  const pending = new Map();
  const logs = [];
  ws.onmessage = (ev) => {
    const msg = JSON.parse(ev.data);
    if (msg.id && pending.has(msg.id)) {
      pending.get(msg.id)(msg);
      pending.delete(msg.id);
    }
    if (msg.method === "Runtime.consoleAPICalled") {
      logs.push(msg.params.args.map((a) => a.value ?? a.description).join(" "));
    }
    if (msg.method === "Runtime.exceptionThrown") {
      logs.push("EXC " + (msg.params.exceptionDetails.exception?.description || msg.params.exceptionDetails.text));
    }
  };
  await new Promise((r) => (ws.onopen = r));

  const send = (method, params = {}) =>
    new Promise((res) => {
      const i = ++id;
      pending.set(i, res);
      ws.send(JSON.stringify({ id: i, method, params }));
    });

  await send("Runtime.enable");
  await send("Page.enable");
  await send("Emulation.setDeviceMetricsOverride", {
    width: 430, height: 932, deviceScaleFactor: 2, mobile: true,
  });
  await send("Page.navigate", { url: URL });
  await sleep(2500);

  const evalJS = async (expr) => {
    const r = await send("Runtime.evaluate", { expression: expr, awaitPromise: true, returnByValue: true });
    if (r.result?.exceptionDetails) return { error: r.result.exceptionDetails.text };
    return r.result?.result?.value;
  };

  const report = {};
  report.title = await evalJS("document.title");
  report.cells = await evalJS("document.querySelectorAll('.reel .cell').length");
  report.imgsLoaded = await evalJS(`[...document.querySelectorAll('.cell img')].filter(i => i.complete && i.naturalWidth > 0).length`);
  report.balanceBefore = await evalJS("document.querySelector('#balance').textContent");

  await evalJS("document.querySelector('#spin').click()");
  await sleep(3200);
  report.afterSpin = await evalJS(`({
    balance: document.querySelector('#balance').textContent,
    win: document.querySelector('#win').textContent,
    spinning: document.querySelector('#spin').disabled,
    banner: document.querySelector('#banner').textContent
  })`);

  // 25 more spins to exercise features
  for (let i = 0; i < 25; i++) {
    await evalJS("document.querySelector('#spin').click()");
    await sleep(1400);
  }
  report.after25 = await evalJS(`({
    balance: document.querySelector('#balance').textContent,
    win: document.querySelector('#win').textContent,
    history: JSON.parse(localStorage.getItem('coral-cash.v1')||'{}').history?.length ?? 0,
    panelOpen: !!document.querySelector('.panel.on')
  })`);

  await send("Page.captureScreenshot", { format: "png" }).then((r) => {
    if (r.result?.data) fs.writeFileSync("/tmp/game-430.png", Buffer.from(r.result.data, "base64"));
  });

  report.console = logs.slice(-12);
  console.log(JSON.stringify(report, null, 1));
  ws.close();
  process.exit(0);
}

main().catch((e) => { console.error("FAIL", e.message); process.exit(1); });
