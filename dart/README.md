# dart/ — DART 그리퍼 제어 참고·실험 폴더

> **안내**: 이 폴더는 표준 Day 9~15 커리큘럼(`02_web/robot_backend/`, `localhost` 전용)과는 **별도의 참고·실험용 폴더**입니다. 수업에서 쓰는 단일 백엔드(`robot_backend.py`, 공통 표준 프로토콜 v1, 포트 `20002`)와는 다른 경로·프로토콜을 씁니다.

## 구조

```text
dart/
├─ README.md                  ← 이 파일
├─ bridge/                    브릿지(FastAPI) + DRL 소켓 서버
│  ├─ bridge.py               POST /bridge/start-order → DART 12346 포트로 PICK/PLACE 전송
│  ├─ pick.cmd                브릿지에 PICK 주문을 보내는 Windows 명령 파일
│  ├─ place.cmd               브릿지에 PLACE 주문을 보내는 Windows 명령 파일
│  └─ pickplace.drl           DART-Platform용 소켓 서버(포트 12346, PICK/PLACE 수신)
└─ dart-ui/                   웹 콘솔(FastAPI, 8080 포트)
   ├─ app.py                  PICK(닫기)·PLACE(열기) 버튼 화면 + /api/status·/api/order
   └─ Makefile                BRIDGE_URL=http://192.168.1.200:8001 uvicorn app:app --host 0.0.0.0 --port 8080
```

## 파일별 역할

### `bridge/`

- **`bridge.py`**: FastAPI 브릿지.
  - `GET /health` — 설정된 DART 대상(`DART_HOST:DART_PORT`)과 옵션 확인.
  - `POST /bridge/start-order` — `{"order_id": "...", "recipe_id": "PICK" | "PLACE"}`을 받아, 명령마다 새 소켓을 열어 로봇(`192.168.1.100:12346`)에 `PICK`/`PLACE` 문자열을 보낸다. 기본 줄 끝은 `\n`(환경변수 `DART_LINE_ENDING`), 전송 후 기본 `POST_ACTION_WAIT=1.0`초 대기.
  - 기본값: `BRIDGE_HOST=0.0.0.0`, `BRIDGE_PORT=8001`, `DART_HOST=192.168.1.100`, `DART_PORT=12346`, `DART_CONNECT_TIMEOUT=3.0`, `DART_READ_TIMEOUT=3.0` — 모두 환경변수로 바꿀 수 있다.
  - `ENABLE_BACKEND_EVENTS=true`일 때만 `BACKEND_EVENT_URL`(기본 `http://192.168.1.200:8000/api/bridge/events`)로 결과를 POST한다(기본 꺼짐).
- **`pickplace.drl`**: DART-Platform에서 실행하는 소켓 서버. `PORT = 12346`, `DO_PICK = 1`(닫기), `DO_PLACE = 2`(열기), `PULSE_SEC = 0.5`초 펄스. `PICK`/`PLACE`를 받아 해당 DO를 0.5초 펄스한 뒤 `DONE\n`을 돌려보낸다.
- **`pick.cmd` / `place.cmd`**: Windows에서 `Invoke-RestMethod`로 `http://127.0.0.1:8001/bridge/start-order`에 `recipe_id` = `PICK` / `PLACE`를 각각 POST하는 짧은 명령 파일.

### `dart-ui/`

- **`app.py`**: 웹 콘솔(FastAPI). 화면에 `Mac FastAPI(8080) → Windows 브릿지 → DART(12346)` 구조로 표시된다. 기본 `BRIDGE_URL=http://192.168.1.200:8001`, `REQUEST_TIMEOUT=10.0`.
  - `GET /` — `PICK (닫기)` / `PLACE (열기)` 버튼과 상태 표시 화면.
  - `GET /api/status` — `httpx`로 브릿지 `GET /health`를 조회해 브릿지 ONLINE/OFFLINE 표시.
  - `POST /api/order` — `order_id`·`recipe_id`를 받아 브릿지 `POST /bridge/start-order`로 전달.
- **`Makefile`**: `BRIDGE_URL=http://192.168.1.200:8001 uvicorn app:app --host 0.0.0.0 --port 8080`으로 실행.

## 실행 흐름 (코드 기준)

`dart-ui(8080, 웹 콘솔)` → `bridge.py(8001)` → `pickplace.drl(12346, 로봇)` 순서로 PICK/PLACE가 전달된다.

1. 로봇(DART-Platform)에서 `bridge/pickplace.drl` 실행(포트 `12346` 대기).
2. 브릿지 PC에서 `uvicorn bridge:app --port 8001` (또는 `python bridge.py`) 실행.
3. `dart/dart-ui`에서 `make`(또는 `uvicorn app:app --port 8080`) 실행 후 브라우저에서 `http://<PC IP>:8080` 접속.
4. `pick.cmd` / `place.cmd`로 브릿지를 직접 호출해 볼 수도 있다.

## 주의 사항

- **표준 커리큘럼과 분리**: Day 9~15 표준 실습은 `02_web/robot_backend/`의 `robot_backend.py`(공통 표준 프로토콜 v1, `JOB_1~3`·`STATUS`, `localhost` 전용)를 쓴다. 이 폴더는 별도의 참고·실험용이며 그 실습을 대체하지 않는다.
- **`--host 0.0.0.0` 바인딩**: `bridge.py`의 기본 `BRIDGE_HOST`가 `0.0.0.0`이고, `dart-ui/Makefile`도 `uvicorn app:app --host 0.0.0.0 --port 8080`으로 실행한다. 기본 설정만으로 모든 네트워크 인터페이스에 열린다. 표준 실습의 "`localhost`/`127.0.0.1` 전용, 인터넷 공개 금지" 원칙과 다르므로, **격리된 교육용 LAN에서 강사 승인하에만** 사용하고 인터넷에 노출하지 않는다. 로컬에서만 쓰려면 `BRIDGE_HOST=127.0.0.1`과 `--host 127.0.0.1`로 바꾼다.
- **포트**: 로봇 DRL 서버 `12346`, 브릿지 `8001`, 웹 콘솔 `8080`. 표준 커리큘럼의 소켓 포트(교육용 예시 `20002`)와 다르다.
- **`httpx` 별도 의존성**: `dart-ui/app.py`는 `httpx`를 import한다. `02_web/day14_service/requirements.txt`에는 fastapi·uvicorn만 있으므로 `pip install httpx`를 따로 해야 한다.
- **프로토콜 차이**: 이 폴더는 `PICK`/`PLACE` 두 명령만 쓰고, `JOB_1~3`·`STATUS`·`RUNNING`/`DONE`/`ERR`/`BUSY` 형태의 공통 표준 프로토콜 v1이 아니다.
- **DO 핀**: `pickplace.drl`의 `DO_PICK=1`, `DO_PLACE=2`(0.5초 펄스)는 Day 6~8 실기 검증본과 같은 값이다. Day 3 `io_map.md`의 `DO-03 GRIP_CMD` 예시와는 다르므로 실제 결선을 확인한다.
