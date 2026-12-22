import os
import time
from typing import Any, Dict, Optional
from urllib.parse import urlparse

import httpx
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

BRIDGE_URL = os.getenv("BRIDGE_URL", "http://192.168.1.200:8001").rstrip("/")
REQUEST_TIMEOUT = float(os.getenv("REQUEST_TIMEOUT", "10.0"))

app = FastAPI(title="Mac DART Gripper Console")


class OrderPayload(BaseModel):
    order_id: str
    recipe_id: str
    metadata: Optional[Dict[str, Any]] = None


HTML_PAGE = """<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>DART / RG2 Console (FastAPI)</title>
  <style>
    body { font-family: -apple-system, sans-serif; background: #0f172a; color: #f8fafc; margin: 0; padding: 24px; }
    .wrap { max-width: 760px; margin: 0 auto; display: grid; gap: 16px; }
    .card { background: #1e293b; border: 1px solid #334155; border-radius: 12px; padding: 18px; }
    .grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-top: 12px; }
    .stat { background: #0f172a; border: 1px solid #334155; border-radius: 10px; padding: 12px; }
    .label { font-size: 12px; color: #94a3b8; }
    .val { font-size: 15px; font-weight: 700; margin-top: 4px; }
    .row { display: flex; gap: 12px; margin-top: 12px; }
    button { padding: 12px 16px; border: 0; border-radius: 8px; font-weight: 700; cursor: pointer; }
    button:disabled { opacity: 0.5; cursor: not-allowed; }
    .pick { background: #38bdf8; color: #082f49; flex: 1; }
    .place { background: #22c55e; color: #052e16; flex: 1; }
    .ghost { background: #334155; color: #f8fafc; }
    .ok { color: #86efac; }
    .err { color: #fca5a5; }
    pre { background: #0b1120; border: 1px solid #334155; border-radius: 8px; padding: 12px; font-size: 12px; max-height: 240px; overflow: auto; }
  </style>
</head>
<body>
  <div class="wrap">
    <div class="card">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <div>
          <h2 style="margin:0;">DART / RG2 제어 콘솔</h2>
          <div class="label">Mac FastAPI(8080) → Windows 브릿지 → DART(12346)</div>
        </div>
        <button class="ghost" onclick="refreshStatus()">상태 새로고침</button>
      </div>
      <div class="grid">
        <div class="stat">
          <div class="label">로봇 IP 주소 / 포트</div>
          <div id="robotTarget" class="val">192.168.1.100:12346</div>
        </div>
        <div class="stat">
          <div class="label">브릿지 IP 주소</div>
          <div id="bridgeIp" class="val">-</div>
        </div>
        <div class="stat">
          <div class="label">브릿지 서버 상태</div>
          <div id="bridgeStatus" class="val">확인 중</div>
        </div>
      </div>
    </div>

    <div class="card">
      <div class="row" style="margin-top:0;">
        <button id="pickBtn" class="pick" onclick="sendCmd('PICK')">PICK (닫기)</button>
        <button id="placeBtn" class="place" onclick="sendCmd('PLACE')">PLACE (열기)</button>
      </div>
    </div>

    <div class="card">
      <div class="label" style="margin-bottom:8px;">실행 로그</div>
      <pre id="log"></pre>
    </div>
  </div>

  <script>
    let busy = false;
    function log(msg) {
      const t = new Date().toLocaleTimeString("ko-KR", { hour12: false });
      const el = document.getElementById("log");
      el.textContent = `[${t}] ${msg}\\n` + el.textContent;
    }

    async function refreshStatus() {
      try {
        const r = await fetch("/api/status", { cache: "no-store" });
        const d = await r.json();
        document.getElementById("bridgeIp").textContent = d.bridge_ip || d.bridge_url;
        const st = document.getElementById("bridgeStatus");
        if (d.bridge_reachable) {
          st.textContent = "ONLINE";
          st.className = "val ok";
          if (d.health && d.health.dart_target) {
            document.getElementById("robotTarget").textContent = d.health.dart_target;
          }
        } else {
          st.textContent = "OFFLINE";
          st.className = "val err";
        }
      } catch (e) {
        const st = document.getElementById("bridgeStatus");
        st.textContent = "ERROR";
        st.className = "val err";
        log("상태 조회 실패: " + e);
      }
    }

    async function sendCmd(cmd) {
      if (busy) return;
      busy = true;
      document.getElementById("pickBtn").disabled = true;
      document.getElementById("placeBtn").disabled = true;
      const orderId = `mac-${Date.now()}`;
      log(`전송: ${orderId} (${cmd})`);
      try {
        const r = await fetch("/api/order", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ order_id: orderId, recipe_id: cmd })
        });
        const body = await r.text();
        if (!r.ok) throw new Error(`HTTP ${r.status}: ${body}`);
        log(`완료 (${cmd}): ${body}`);
        await refreshStatus();
      } catch (e) {
        log(`실패 (${cmd}): ${e}`);
      } finally {
        busy = false;
        document.getElementById("pickBtn").disabled = false;
        document.getElementById("placeBtn").disabled = false;
      }
    }

    refreshStatus();
    setInterval(() => { if (!busy) refreshStatus(); }, 3000);
  </script>
</body>
</html>
"""


def _extract_bridge_ip(bridge_url: str) -> str:
    parsed = urlparse(bridge_url)
    host = parsed.hostname or bridge_url
    return f"{host}:{parsed.port}" if parsed.port else host


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return HTML_PAGE


@app.get("/api/status")
async def status() -> Dict[str, Any]:
    bridge_ip = _extract_bridge_ip(BRIDGE_URL)
    try:
        async with httpx.AsyncClient(timeout=3.0) as client:
            res = await client.get(f"{BRIDGE_URL}/health")
            res.raise_for_status()
            return {
                "bridge_url": BRIDGE_URL,
                "bridge_ip": bridge_ip,
                "bridge_reachable": True,
                "health": res.json(),
            }
    except Exception as exc:
        return {
            "bridge_url": BRIDGE_URL,
            "bridge_ip": bridge_ip,
            "bridge_reachable": False,
            "error": str(exc),
        }


@app.post("/api/order")
async def order(payload: OrderPayload) -> Dict[str, Any]:
    cmd = payload.recipe_id.strip().upper()
    if cmd not in ("PICK", "PLACE"):
        raise HTTPException(status_code=400, detail="recipe_id must be PICK or PLACE")

    req_body = {
        "order_id": payload.order_id or f"mac-{int(time.time() * 1000)}",
        "recipe_id": cmd,
        "metadata": payload.metadata,
    }
    try:
        async with httpx.AsyncClient(timeout=REQUEST_TIMEOUT) as client:
            res = await client.post(f"{BRIDGE_URL}/bridge/start-order", json=req_body)
            res.raise_for_status()
            return res.json()
    except httpx.HTTPStatusError as exc:
        raise HTTPException(status_code=exc.response.status_code, detail=exc.response.text) from exc
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Bridge request failed: {exc}") from exc
