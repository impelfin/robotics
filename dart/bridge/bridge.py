import json
import os
import socket
import threading
import time
import urllib.error
import urllib.request
from typing import Any, Dict, Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# --- 네트워크 및 브릿지 설정 ---
BRIDGE_HOST = os.getenv("BRIDGE_HOST", "0.0.0.0")
BRIDGE_PORT = int(os.getenv("BRIDGE_PORT", "8001"))

DART_HOST = os.getenv("DART_HOST", "192.168.1.100")
DART_PORT = int(os.getenv("DART_PORT", "12346"))
DART_CONNECT_TIMEOUT = float(os.getenv("DART_CONNECT_TIMEOUT", "3.0"))
DART_READ_TIMEOUT = float(os.getenv("DART_READ_TIMEOUT", "3.0"))
DART_LINE_ENDING = os.getenv("DART_LINE_ENDING", "\n")  # 필요 시 "\r\n"으로 변경
WAIT_DART_REPLY = os.getenv("WAIT_DART_REPLY", "false").lower() == "true"
POST_ACTION_WAIT = float(os.getenv("POST_ACTION_WAIT", "1.0"))

# 맥북 백엔드 이벤트 통지 (필요 시 활성화)
ENABLE_BACKEND_EVENTS = os.getenv("ENABLE_BACKEND_EVENTS", "false").lower() == "true"
BACKEND_EVENT_URL = os.getenv(
    "BACKEND_EVENT_URL", "http://192.168.1.200:8000/api/bridge/events"
)


class StartOrderRequest(BaseModel):
    order_id: str
    recipe_id: str
    metadata: Optional[Dict[str, Any]] = None


class DartSocketClient:
    """DART 12346 포트에 매 명령마다 새 소켓으로 전송하고 닫는 클라이언트."""

    def __init__(self, host: str, port: int) -> None:
        self.host = host
        self.port = port
        self._lock = threading.Lock()

    def send_command(self, cmd: str) -> str:
        normalized = cmd.strip().upper()
        if normalized not in ("PICK", "PLACE"):
            raise ValueError(f"Unsupported recipe_id/command: {cmd}")

        payload = (normalized + DART_LINE_ENDING).encode("utf-8")

        with self._lock:
            sock = socket.create_connection(
                (self.host, self.port), timeout=DART_CONNECT_TIMEOUT
            )
            try:
                sock.settimeout(DART_READ_TIMEOUT)
                sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
                sock.sendall(payload)
                print(f"[DART] sent cmd={normalized} (fresh socket)")

                reply = ""
                if WAIT_DART_REPLY:
                    data = sock.recv(256)
                    reply = data.decode("utf-8", errors="ignore").strip() if data else ""
                    print(f"[DART] resp cmd={normalized} -> {reply}")

                if POST_ACTION_WAIT > 0:
                    time.sleep(POST_ACTION_WAIT)
                return reply or "SENT"
            finally:
                try:
                    sock.close()
                except OSError:
                    pass

    def close(self) -> None:
        return


dart_client = DartSocketClient(DART_HOST, DART_PORT)


def notify_backend(event_payload: Dict[str, Any]) -> None:
    if not ENABLE_BACKEND_EVENTS:
        return
    body = json.dumps(event_payload).encode("utf-8")
    req = urllib.request.Request(
        BACKEND_EVENT_URL,
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=2.0) as resp:
            print(f"[BACKEND] status={resp.status}")
    except (urllib.error.URLError, TimeoutError) as exc:
        print(f"[BACKEND] notify failed: {exc}")


app = FastAPI(title="DART Fresh-Socket Bridge")


@app.get("/health")
def health() -> Dict[str, Any]:
    return {
        "status": "ok",
        "dart_target": f"{DART_HOST}:{DART_PORT}",
        "line_ending": repr(DART_LINE_ENDING),
        "wait_reply": WAIT_DART_REPLY,
        "post_action_wait": POST_ACTION_WAIT,
    }


@app.post("/bridge/start-order")
def start_order(req: StartOrderRequest) -> Dict[str, Any]:
    cmd = req.recipe_id.strip().upper()
    if cmd not in ("PICK", "PLACE"):
        raise HTTPException(status_code=400, detail=f"Invalid recipe_id: {req.recipe_id}")

    print(f"[ROBOT] order_id={req.order_id} cmd={cmd} -> DART/DRL 트리거")
    try:
        dart_reply = dart_client.send_command(cmd)
    except (OSError, TimeoutError, RuntimeError) as exc:
        notify_backend(
            {
                "order_id": req.order_id,
                "recipe_id": cmd,
                "status": "error",
                "detail": str(exc),
            }
        )
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    result = {
        "status": "ok",
        "order_id": req.order_id,
        "recipe_id": cmd,
        "dart_reply": dart_reply,
    }
    notify_backend(result)
    return result


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host=BRIDGE_HOST, port=BRIDGE_PORT)