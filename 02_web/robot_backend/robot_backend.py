# robot_backend.py — Day 12~14 공통 단일 백엔드 (FastAPI)
# 실행(기본 Mock): pip install fastapi uvicorn
#       uvicorn robot_backend:app --reload --port 8000
# 실행(실물 로봇): 아래 ROBOT_MODE를 "real"로 바꾸거나, 실행 전에 환경변수로 지정한다.
#       PowerShell : $env:ROBOT_MODE="real"; uvicorn robot_backend:app --reload --port 8000
#       macOS/Linux: ROBOT_MODE=real uvicorn robot_backend:app --reload --port 8000
# 확인: http://localhost:8000/docs
# 주의: 이 서버는 localhost 교육용입니다. 인터넷에 공개하지 않는다.
#       real 모드에서는 실물 연동 전 작업 공간에 사람이 없는지, E-Stop 위치를 반드시 확인한다.
import os
import socket
import threading
import time
import uuid
from collections import deque
from datetime import datetime

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# ===== 전환 스위치: 이 한 줄(또는 환경변수 ROBOT_MODE)만 바꾸면 Mock <-> 실물 =====
ROBOT_MODE = os.environ.get("ROBOT_MODE", "mock").strip().lower()   # "mock" 또는 "real"
# ================================================================================
if ROBOT_MODE not in ("mock", "real"):
    raise ValueError("ROBOT_MODE는 'mock' 또는 'real'만 사용합니다.")

# 공통 표준 프로토콜 v1 — 전원 동일 (명령/응답 이름·형식 변경 금지)
ALLOWED_JOBS = {"JOB_1", "JOB_2", "JOB_3"}   # 승인된 작업만 실행
STATUS_CMD = "STATUS"                         # 로봇 상태 조회 명령

# 실물 모드(real)에서만 쓰는 값
ROBOT_IP = "192.168.1.100"     # 두산 협동로봇 (교육장 고정 IP)
ROBOT_PORT = 20002             # 교육용 예시 포트
ROBOT_TIMEOUT_S = 10.0         # 연결·STATUS·첫 응답 대기 최대 시간(초). 타임아웃 시 성공으로 가정하지 않는다.
ROBOT_JOB_TIMEOUT_S = 30.0     # RUNNING: 수신 후 DONE:/ERR:/BUSY: 대기 최대 시간(초). 실제 작업 실행 시간 고려.

# 가짜 로봇(mock)에서만 쓰는 값
MOCK_WORK_SECONDS = 5.0        # 가짜 로봇이 일하는 시간(5초)
MOCK_TIMEOUT_SECONDS = 10.0    # 이 시간 안에 끝나지 않으면 타임아웃으로 처리(교육용 시나리오)

app = FastAPI(title="로봇-웹 단일 백엔드 (ROBOT_MODE=mock/real, 교육용)")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # 교육용 로컬 실습 한정 — 인터넷 공개 금지
    allow_methods=["*"],
    allow_headers=["*"],
)

task_queue = deque()         # 아직 처리하지 않은 작업이 줄 서는 곳 (은행 번호표)
logs = deque(maxlen=50)      # 최근 로그 50개만 기억
robot_status = {
    "mode": ROBOT_MODE.upper(),   # MOCK = 가짜 로봇 / REAL = 실물 로봇
    "connected": ROBOT_MODE == "mock",   # mock은 항상 연결된 것으로 본다
    "state": "IDLE",              # IDLE(대기 중) / WORKING(작업 중) / ERROR(오류)
    "busy": False,                # True = 로봇이 작업 중(중복 클릭 잠금)
    "current_job": None,
    "current_request_id": None,
    "last_request_id": None,
    "last_message": "가짜(Mock) 로봇 대기 중" if ROBOT_MODE == "mock" else "실물 로봇 연결 대기 중",
}


def now_text() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def new_request_id() -> str:
    return "req_" + uuid.uuid4().hex[:8]


def add_log(request_id: str | None, msg: str) -> None:
    """로그에 시간과 요청 ID를 함께 남긴다."""
    tag = request_id or "system"
    logs.appendleft(f"[{now_text()}][{tag}] {msg}")


class RunRequest(BaseModel):
    job_id: str = "JOB_1"     # 예: "JOB_1", "JOB_2", "JOB_3"


# ---------------------------------------------------------------------------
# mock 모드: 진짜 로봇 없이 5초 동안 일하는 가짜 로봇
# ---------------------------------------------------------------------------
def mock_execute() -> None:
    """가짜 로봇의 작업 시간을 흉내 낸다. 타임아웃 시나리오면 TimeoutError."""
    if MOCK_WORK_SECONDS > MOCK_TIMEOUT_SECONDS:
        time.sleep(MOCK_TIMEOUT_SECONDS)
        raise TimeoutError("MOCK 타임아웃 시나리오")
    time.sleep(MOCK_WORK_SECONDS)


# ---------------------------------------------------------------------------
# real 모드: 두산 협동로봇(192.168.1.100:20002)과 TCP 소켓으로 대화
# ---------------------------------------------------------------------------
def read_until_final(sock: socket.socket, request_id: str) -> str:
    """로봇 응답을 개행(\n) 단위로 해석한다. DONE / ERR:... / BUSY:... 를 돌려준다."""
    buffer = ""
    while True:
        chunk = sock.recv(1024)          # 타임아웃이면 socket.timeout이 발생한다
        if not chunk:
            raise ConnectionError("로봇 응답이 비어 있습니다(연결 끊김)")
        buffer += chunk.decode("utf-8")
        while "\n" in buffer:
            line, buffer = buffer.split("\n", 1)
            resp = line.strip()
            if not resp:
                continue
            add_log(request_id, f"로봇 응답: {resp}")
            if resp.startswith("RUNNING"):
                sock.settimeout(ROBOT_JOB_TIMEOUT_S)   # 작업 실행 중에는 DONE/ERR/BUSY까지 더 오래 기다린다
                continue                  # DONE 또는 ERR/BUSY가 올 때까지 계속 기다린다
            if resp.startswith("DONE"):
                return "DONE"
            if resp.startswith("ERR") or resp.startswith("BUSY"):
                return resp
            add_log(request_id, f"해석할 수 없는 응답: {resp}")


def read_status_reply(sock: socket.socket, request_id: str | None) -> str:
    """STATUS 명령의 응답(STATE:IDLE / STATE:BUSY / STATE:ERROR)을 읽는다."""
    buffer = ""
    while True:
        chunk = sock.recv(1024)
        if not chunk:
            raise ConnectionError("로봇 응답이 비어 있습니다(연결 끊김)")
        buffer += chunk.decode("utf-8")
        while "\n" in buffer:
            line, buffer = buffer.split("\n", 1)
            resp = line.strip()
            if not resp:
                continue
            add_log(request_id, f"로봇 상태 응답: {resp}")
            if resp.startswith("STATE"):
                return resp
            add_log(request_id, f"해석할 수 없는 응답: {resp}")


def open_robot_socket() -> socket.socket:
    """로봇 소켓 서버에 연결한다. 연결 직후 STATUS로 로봇 상태를 확인한다."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(5.0)                       # 연결 대기 시간
    try:
        sock.connect((ROBOT_IP, ROBOT_PORT))
        sock.settimeout(ROBOT_TIMEOUT_S)       # 응답 대기 타임아웃
        sock.sendall((STATUS_CMD + "\n").encode("utf-8"))
        state_reply = read_status_reply(sock, None)
        add_log(None, f"STATUS 확인: {state_reply}")
    except Exception:
        try:
            sock.close()
        except OSError:
            pass
        raise
    return sock


def close_socket(sock: socket.socket | None) -> None:
    if sock:
        try:
            sock.close()
        except OSError:
            pass


def robot_worker() -> None:
    """대기열에서 작업을 하나씩 꺼내 처리하는 워커. mock/real은 내부에서 갈린다."""
    sock = None
    while True:
        try:
            # ERROR(타임아웃·로봇 오류·작업 중 끊김)는 강사 확인 후 /api/clear 전까지
            # 새 작업 전송도 자동 재시도도 하지 않는다.
            if robot_status["state"] == "ERROR":
                time.sleep(0.2)
                continue

            # 1) real 모드: 연결이 없으면 로봇의 소켓 서버(robot_server_team.drl)에 연결한다
            if ROBOT_MODE == "real" and sock is None:
                sock = open_robot_socket()
                robot_status.update(connected=True, last_message=f"로봇({ROBOT_IP}) 연결됨")
                add_log(None, f"두산 협동로봇({ROBOT_IP}:{ROBOT_PORT}) 연결 성공")

            if not task_queue:
                time.sleep(0.2)
                continue

            # 2) 대기열에서 작업을 하나 꺼낸다
            job = task_queue.popleft()
            job_id = job["job_id"]
            request_id = job["request_id"]
            robot_status.update(
                state="WORKING",
                busy=True,
                current_job=job_id,
                current_request_id=request_id,
                last_message=f"{job_id} 작업 중... ({robot_status['mode']})",
            )
            add_log(request_id, f"작업 시작: {job_id} [{robot_status['mode']}]")

            if ROBOT_MODE == "mock":
                # 3-mock) 가짜 로봇: 5초 기다린 뒤 완료 (타임아웃 시나리오면 TimeoutError)
                mock_execute()
            else:
                # 3-real) 실물 로봇에 공통 표준 명령(JOB_x\n)을 보내고 응답을 해석한다
                try:
                    sock.sendall((job_id + "\n").encode("utf-8"))
                    add_log(request_id, f"로봇으로 전송: {job_id} (개행 포함)")
                    result = read_until_final(sock, request_id)
                finally:
                    sock.settimeout(ROBOT_TIMEOUT_S)  # 완료/오류/탈출 시 첫 응답 대기 시간으로 복원
                if result.startswith("BUSY"):
                    # 로봇이 작업 중이라 실행하지 않았다는 뜻 — 성공이 아니다. 자동 재시도 금지.
                    robot_status.update(
                        state="ERROR",
                        busy=False,
                        current_job=None,
                        current_request_id=None,
                        last_message=(
                            f"로봇 BUSY 응답({result}) — 실행되지 않음. "
                            "/api/status로 확인 후 강사 승인 재개(자동 재시도 안 함)"
                        ),
                    )
                    add_log(request_id, f"로봇 BUSY 응답: {result} — 실행되지 않음, 자동 재시도 안 함")
                    continue
                if not result.startswith("DONE"):
                    robot_status.update(
                        state="ERROR",
                        busy=False,
                        current_job=None,
                        current_request_id=None,
                        last_message=(
                            f"로봇 오류 응답: {result} — 성공 여부 미확인. "
                            "자동 재시도 안 함, 상태 확인 후 강사 승인"
                        ),
                    )
                    add_log(request_id, f"로봇 오류: {result} — 자동 재시도 안 함")
                    continue

            # 4) 완료
            robot_status.update(
                state="IDLE",
                busy=False,
                current_job=None,
                current_request_id=None,
                last_message=f"{job_id} 작업 완료",
            )
            add_log(request_id, f"작업 완료: {job_id}")

        except (TimeoutError, socket.timeout) as exc:
            request_id = robot_status.get("current_request_id")
            job_id = robot_status.get("current_job")
            if ROBOT_MODE == "real":
                robot_status.update(connected=False)
            if job_id:
                # 작업 중 타임아웃: 성공으로 가정하지 않는다. 같은 모션 명령을 자동 재시도하지 않는다.
                robot_status.update(
                    state="ERROR",
                    busy=False,
                    last_message=(
                        f"{job_id} 응답 시간 초과 — 성공 여부 미확인. "
                        "/api/status로 확인 후 강사 승인 재개(자동 재시도 안 함)"
                    ),
                )
                add_log(request_id, f"타임아웃: {job_id} 응답 없음 — 성공으로 가정하지 않음, 자동 재시도 안 함")
            else:
                robot_status.update(state="IDLE", last_message=f"로봇 연결 시간 초과({ROBOT_IP}) — 2초 후 재시도")
                add_log(None, f"연결 시간 초과: {exc}")
            close_socket(sock)
            sock = None
            time.sleep(2.0)

        except (ConnectionError, OSError) as exc:
            request_id = robot_status.get("current_request_id")
            job_id = robot_status.get("current_job")
            robot_status.update(connected=False)
            if job_id:
                robot_status.update(
                    state="ERROR",
                    busy=False,
                    last_message=(
                        f"{job_id} 연결 끊김 — 성공 여부 미확인. "
                        "/api/status로 확인 후 강사 승인 재개(자동 재시도 안 함)"
                    ),
                )
                add_log(request_id, f"연결 끊김: {job_id} — 성공 여부 미확인, 자동 재시도 안 함")
            else:
                robot_status.update(state="IDLE", last_message=f"연결 끊김({ROBOT_IP}) — 2초 후 재시도")
                add_log(None, f"연결 오류: {exc}")
            close_socket(sock)
            sock = None
            time.sleep(2.0)

        except Exception as exc:  # 예상하지 못한 오류도 성공으로 처리하지 않는다
            request_id = robot_status.get("current_request_id")
            robot_status.update(
                connected=False,
                state="ERROR",
                busy=False,
                last_message=f"백엔드 오류: {exc} — 자동 재시도 안 함, 상태 확인 후 강사 승인",
            )
            add_log(request_id, f"백엔드 오류: {exc} — 자동 재시도 안 함")
            close_socket(sock)
            sock = None
            time.sleep(2.0)


threading.Thread(target=robot_worker, daemon=True).start()


@app.post("/api/run")
def run_job(req: RunRequest):
    request_id = new_request_id()

    if req.job_id not in ALLOWED_JOBS:
        add_log(request_id, f"알 수 없는 작업 요청 거부: {req.job_id}")
        return {
            "ok": False,
            "code": "INVALID_JOB",
            "request_id": request_id,
            "message": f"{req.job_id}는 없는 작업이에요. JOB_1~JOB_3 중 하나를 보내세요.",
        }

    if robot_status["state"] == "ERROR":
        add_log(request_id, f"요청 거부(ERROR 상태): {req.job_id}")
        return {
            "ok": False,
            "code": "ERROR_STATE",
            "request_id": request_id,
            "message": "오류 상태입니다. /api/status로 확인하고 강사와 함께 초기화하세요.",
        }

    # busy 상태 잠금: 같은 JOB이 이미 실행 중이면 두 번 실행하지 않는다.
    if robot_status["state"] == "WORKING" and robot_status["current_job"] == req.job_id:
        add_log(request_id, f"중복 요청 거부(BUSY): {req.job_id}")
        return {
            "ok": False,
            "code": "BUSY",
            "busy": True,
            "request_id": request_id,
            "message": f"{req.job_id}가 이미 실행 중입니다. 같은 JOB을 두 번 보내지 않습니다.",
        }

    # 같은 JOB이 이미 대기열에 있어도 중복으로 받지 않는다.
    if any(item["job_id"] == req.job_id for item in task_queue):
        add_log(request_id, f"중복 대기 요청 거부(BUSY): {req.job_id}")
        return {
            "ok": False,
            "code": "BUSY",
            "busy": True,
            "request_id": request_id,
            "message": f"{req.job_id}가 이미 대기 중입니다. 중복 요청을 받지 않습니다.",
        }

    task_queue.append({"job_id": req.job_id, "request_id": request_id, "requested_at": now_text()})
    robot_status["last_request_id"] = request_id
    add_log(request_id, f"작업 요청 접수: {req.job_id} (대기 {len(task_queue)}건)")
    return {"ok": True, "accepted": req.job_id, "request_id": request_id, "queue_length": len(task_queue)}


@app.get("/api/status")
def get_status():
    return {
        **robot_status,
        "timeout_s": MOCK_TIMEOUT_SECONDS if ROBOT_MODE == "mock" else ROBOT_TIMEOUT_S,
        "queue_length": len(task_queue),
        "queue_list": list(task_queue),
        "logs": list(logs),
    }


@app.post("/api/clear")
def clear_queue():
    """대기열 비우기. ERROR 상태는 강사 확인 후에만 초기화한다. E-Stop이 아니다."""
    task_queue.clear()
    if robot_status["state"] == "ERROR":
        robot_status.update(
            state="IDLE",
            busy=False,
            current_job=None,
            current_request_id=None,
            last_message="오류 확인 후 초기화됨(강사 승인)",
        )
        add_log(None, "오류 상태 초기화(강사 확인 후)")
        return {"ok": True, "message": "대기열과 오류 상태를 초기화했습니다. 로봇 상태를 다시 확인하세요."}
    if robot_status["state"] == "WORKING":
        add_log(None, "대기열 비움(현재 작업은 계속)")
        return {"ok": True, "message": "대기열만 비웠습니다. 현재 작업은 계속됩니다."}
    add_log(None, "대기열을 비웠습니다.")
    return {"ok": True, "message": "대기열이 비워졌습니다."}
