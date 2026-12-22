# 두산 협동로봇 + 바이브 코딩 웹서비스 실습 예제 폴더

이 폴더는 「두산 협동로봇 + 바이브 코딩 웹서비스 연동 15일 상세 강의교안(v1.0 최종본)」의 **실습 소스 파일을 교안과 같은 내용 그대로 파일로 꺼내 놓은 것**입니다.
교안 부록 A의 저장소 구조(`doosan_robot_course/`)를 그대로 따랐고, 코드·템플릿 내용은 바꾸지 않았습니다. 이 안내용 `README.md`들만 새로 썼습니다.

- 과정: 2026-12-29(화) 개강 ~ 2027-01-19(화) 종강, 15일(120시간), 1/1(금) 휴강
- **Day 1~8 (`00_setup/`, `01_robot/`)**: 모듈 7 — 두산 협동로봇 실습 (실물 로봇 필요)
- **Day 9~15 (`02_web/`)**: 모듈 8 — 바이브 코딩·로봇-웹서비스 연동 (내 PC에서 실행)

---

## 로봇-웹서비스 연동 구조

![로봇-웹서비스 연동 구조 (v1.0 단일 백엔드)](assets/robot-web-architecture.png)

브라우저 UI는 `robot_backend.py`(FastAPI 단일 백엔드)에 HTTP(JSON)로 요청하고, 백엔드는 `ROBOT_MODE` 값에 따라 가짜 로봇(`mock`) 또는 두산 협동로봇(`real`, TCP 소켓 `192.168.1.100:20002`)과 연결합니다.

---

## 1. 폴더 한눈에 보기

```text
두산_협동로봇_위크샵/
├─ README.md                       ← 이 파일 (먼저 읽어 주세요)
├─ 00_setup/                       Day 1: 설치 전 기록표, 네트워크 점검, 조그 기록
├─ 01_robot/                       Day 2~8: 로봇 실습 자료 (일차별 폴더)
│  ├─ day02_coordinate/            coordinate_record.md
│  ├─ day03_motion/                cycle_time_log.md
│  ├─ day04_gripper/               gripper_setup.md, io_map.md, io_interlock_pseudo.md
│  ├─ day05_force/                 force_safety_checklist.md, force_params.md
│  ├─ day06_drl/                   module_motion.drl, drl_compare.md
│  ├─ day07_comm/                  robot_server.drl, pc_client.py, protocol_v1.md, lab7_failure_case.md
│  └─ day08_practice/              robot_server_team.drl, robot_web_contract_v1.md, scenario_template.md, test_log.md
├─ 02_web/                         Day 9~15: 웹·바이브 코딩 실습 자료 (일차별 폴더)
│  ├─ robot_backend/               robot_backend.py, robot_page.html   ← Day 12~14 공용
│  ├─ day09_structure/             hello_api.py, 구조 워크시트 5종
│  ├─ day10_vibe_basics/           app.py, index.html, prompt_template.md, vibe_debug_card.md, ai_edit_checklist.md, prompt_log.md
│  ├─ day11_debug/                 bug_log.md, test_checklist.md, debug_prompt_examples.md
│  ├─ day12_mock/                  queue_test.md
│  ├─ day13_bridge/                bridge_explained.md, live_test_log.md
│  ├─ day14_service/               service_templates.md, my_service_plan.md, requirements.txt, README_template.md
│  └─ day15_wrap/                  readme_checklist.md, feedback_note.md, retrospective.md
└─ docs/                           공통 참고 문서
   ├─ protocol_v1.md               로봇 소켓 프로토콜 v1 (01_robot/day07_comm의 같은 파일)
   ├─ robot_web_contract_v1.md     로봇-웹 연동 계약서 v1 (01_robot/day08_practice의 같은 파일)
   └─ troubleshooting_report.md    공통 트러블슈팅 가이드 (교안 부록 B)
```

> 각 폴더에는 그 폴더만 보고 실행할 수 있는 짧은 `README.md`가 하나씩 들어 있습니다.

---

## 2. 준비물

| 항목 | 내용 |
| :--- | :--- |
| Python | **3.10 이상** (교안 2.1) |
| 패키지 설치 | `pip install -r 02_web/day14_service/requirements.txt` (fastapi, uvicorn) — 한 번만 |
| 브라우저 | Chrome 또는 Edge (F12 개발자도구 사용) |
| 편집기·AI 코딩 툴 | Cursor (또는 VS Code + AI 코딩 확장) |
| 로봇 (Day 1~8, Day 13 실물 확인 때만) | 두산 협동로봇 `192.168.1.100`, 그리퍼 관리 주소 `192.168.1.1`, 실습 PC `192.168.1.200` |

패키지 설치는 이 폴더에서 한 줄이면 됩니다.

```powershell
pip install -r 02_web/day14_service/requirements.txt
```

- `pip`가 안 되면 `python -m pip install -r 02_web/day14_service/requirements.txt` 를 실행해 보세요. (Windows에서 `python` 대신 `py`를 쓴다면 `py -m pip ...`)
- `uvicorn` 명령을 찾지 못하면 `python -m uvicorn ...` 으로 실행하면 됩니다. (예: `python -m uvicorn robot_backend:app --reload --port 8000`)

---

## 3. 일차별 실행 순서

| Day | 하는 일 | 이 폴더에서 열어 볼 곳 | 실행 (핵심 명령) |
| :---: | :--- | :--- | :--- |
| 1 | 설치·네트워크·조그 | `00_setup/` | PowerShell에서 `.\net_check.ps1` 실행, 기록표 작성 |
| 2 | 좌표계·직접 교시 | `01_robot/day02_coordinate/` | 실물 로봇 측정 → `coordinate_record.md` 기록 |
| 3 | 모션·팔레타이징 | `01_robot/day03_motion/` | 실물 로봇 실행 → `cycle_time_log.md` 기록 |
| 4 | 그리퍼·DI/DO | `01_robot/day04_gripper/` | 브라우저에서 `http://192.168.1.1` → 기록 |
| 5 | 힘 제어·순응 제어 | `01_robot/day05_force/` | 체크리스트 확인 후 `force_params.md` 기록 |
| 6 | DRL 기초·함수 1개 | `01_robot/day06_drl/` | DART-Studio에 `module_motion.drl` 추가 → 시뮬레이터 확인 |
| 7 | TCP/IP 소켓 통신 | `01_robot/day07_comm/` | 로봇에서 `robot_server.drl` 실행 → PC에서 `python pc_client.py` |
| 8 | 통합 실습·계약서 v1 | `01_robot/day08_practice/` | 로봇에서 `robot_server_team.drl` 실행 → 계약서 작성 |
| 9 | 로봇-웹 전체 구조 | `02_web/day09_structure/` | `cd 02_web/day09_structure` → `uvicorn hello_api:app --reload --port 8000` → http://localhost:8000/docs |
| 10 | 바이브 코딩 첫걸음 | `02_web/day10_vibe_basics/` | `cd 02_web/day10_vibe_basics` → `uvicorn app:app --reload --port 8000` → `index.html` 열기 |
| 11 | 확인하고 고치기 | `02_web/day11_debug/` | Day 10 서버로 오류 4종을 일부러 내고 `bug_log.md` 기록 |
| 12 | 가짜(Mock) 로봇 | `02_web/robot_backend/`, `02_web/day12_mock/` | `cd 02_web/robot_backend` → `uvicorn robot_backend:app --reload --port 8000` (기본 mock) → `robot_page.html` 열기 |
| 13 | 실물 로봇 연결 | `02_web/robot_backend/` (같은 파일), `02_web/day13_bridge/` | `ROBOT_MODE=real` 1줄 전환 (아래 4번 참고) → `live_test_log.md` 기록 |
| 14 | 내 작은 웹서비스 | `02_web/day14_service/` | `pip install -r requirements.txt` → 템플릿 1개 선택, 기능 1개 완성 |
| 15 | 정리·회고 | `02_web/day15_wrap/` | README 최종 점검 → 서로 써보기 → 회고 |

> **Day 1~8은 실물 로봇과 DART-Platform/Studio가 있어야 실행됩니다.** 로봇 차례를 기다리는 동안에는 DART-Studio 오프라인 프로젝트로 좌표·경로·DRL 문법·I/O 순서를 미리 확인해 두세요(실제 실행은 강사 승인하 저속으로). 실행 순서는 바로 아래 「실물 로봇 없이 오프라인 실행 순서」에 있습니다.
> **Day 9~15는 실물 로봇 없이 내 PC에서 바로 실행됩니다.**

---

## 실물 로봇 없이 오프라인 실행 순서 (DART-Studio V2 내장 시뮬레이터)

실물 로봇이 없어도 DART-Studio V2에 내장된 시뮬레이터로 `.drl` 파일을 실행해 볼 수 있습니다. (DART-Studio V2 `V2.12.6` 기준)

1. **`Home > Set Robot Type`**에서 로봇 모델을 선택합니다(기본값 `M1013`, 안내 팝업은 `OK`).
2. **`Home > Run Simulator`**를 클릭합니다 → 뜨는 진행 창은 **닫지 말고** `Running` 표시를 확인합니다.
3. 이미 연결된 상태라면 **`Home > Disconnect`**를 누르고, **`Target`**을 **`Simulator`**(`127.0.0.1`)로 바꿉니다.
4. **`Home > Connect`**를 클릭합니다.
5. `Ctrl+N`(새 프로젝트) 또는 `Ctrl+O`로 프로젝트를 연 뒤 `Project Explorer > Source Files`에서 `.drl` 파일을 엽니다(외부 파일은 우클릭 `Import Existing File`).
6. 상단 툴바 실행 대상을 **`Virtual`**로 두고 **`Play (F5)`**로 실행합니다(정지 `Shift+F5` / 일시정지 `Ctrl+Alt+Break` / 한 줄씩 `F10`).

- 시뮬레이터에 연결하면 자동 모드 전환 없이 바로 `F5`로 실행할 수 있습니다.
- 위 내장 시뮬레이터 절차는 **DART-Studio V2(`V2.12.6`)** 기준입니다. V3에는 내장 시뮬레이터가 없고 별도 `DART-Services`(Docker Compose)를 사용합니다.
- 참고: [DART-Studio Simulator — Doosan Robotics](https://robotics.doosan.com/hc/en-us/articles/16101023157903--DART-Studio-Simulator)
- 오프라인 실행 성공은 실물 궤적의 안전 검증을 대신하지 않습니다. 실제 실행은 강사 승인 후 저속으로 합니다.

---

## 4. 먼저 Mock(가짜 로봇)으로 돌려보고, 실물은 1줄만 바꿔요

Day 12~14의 `robot_backend.py`는 `ROBOT_MODE` 값 **하나만** 바꾸면 가짜 로봇(`mock`) ↔ 실물 로봇(`real`)이 바뀝니다. 파일은 그대로입니다.
기본값이 `mock`이라, 아무것도 바꾸지 않으면 실물 로봇은 움직이지 않습니다.

### ① 먼저 Mock으로 (실물 로봇 불필요)

```powershell
cd 02_web/robot_backend
uvicorn robot_backend:app --reload --port 8000        # 기본 ROBOT_MODE=mock
```

→ 브라우저에서 `02_web/robot_backend/robot_page.html` 파일을 엽니다.
→ `JOB_1` 버튼을 누르면 5초 동안 `WORKING` → 다시 `IDLE`로 돌아옵니다. API 확인은 http://localhost:8000/docs
→ `uvicorn` 명령이 없으면 `python -m uvicorn robot_backend:app --reload --port 8000` 로 실행합니다.
→ `--port 8000`이 이미 쓰이고 있으면 `--port 8001`로 바꾸고 `robot_page.html`의 `API` 주소도 함께 바꿉니다.

### ② 실물 로봇으로 바꿀 때 (`ROBOT_MODE=real`)

```powershell
$env:ROBOT_MODE="real"; uvicorn robot_backend:app --reload --port 8000   # Windows PowerShell
```

```bash
ROBOT_MODE=real uvicorn robot_backend:app --reload --port 8000            # macOS/Linux
```

또는 `robot_backend.py` 맨 위의 `ROBOT_MODE = os.environ.get("ROBOT_MODE", "mock")` 에서 `"mock"`만 `"real"`로 바꿔 저장해도 됩니다.

**`real`로 바꿀 때 꼭 지킬 것**

1. **E-Stop 위치 확인, 작업 공간에 사람·불필요한 공작물이 없음 확인, 강사 입회 아래 낮은 속도로 첫 실행.**
2. 로봇에서 `robot_server_team.drl`(공통 표준 프로토콜 v1)이 실행 중이어야 연결됩니다 (`192.168.1.100:20002`).
3. 먼저 `GET /api/status`에서 `mode: "REAL"`, `connected: true`, `state: "IDLE"` 인지 확인합니다.
4. `JOB_1`은 한 번만, 저속으로 실행합니다. 끝나면 `ROBOT_MODE`를 다시 `mock`으로 되돌립니다.
5. `ROBOT_MODE`에는 `mock` 또는 `real`만 쓸 수 있습니다. 오타가 나면 서버가 시작할 때 오류를 알려 줍니다.
6. **타임아웃·연결 끊김이 나면 성공으로 가정하지 않습니다.** `/api/status`로 확인하고, 같은 모션 명령을 자동으로 다시 보내지 않습니다. 강사 확인 후 `/api/clear`로 초기화합니다.
7. 같은 JOB을 작업 중에 또 누르면 `BUSY`로 거부되어 한 번만 실행됩니다.

---

## 5. 안전 수칙 (꼭 지켜 주세요)

- **비밀값을 넣지 않습니다.** 비밀번호·토큰·API 키·개인정보(이름·전화·이메일 등)를 코드·프롬프트·README·화면 캡처·Git에 남기지 않습니다. 그리퍼 같은 장비의 초기 접속 정보는 강사만 관리하며, 이 폴더와 예제에는 들어 있지 않습니다.
- **실습 서버는 localhost 전용입니다.** `http://localhost:8000`(또는 `127.0.0.1:8000`)에서만 실행합니다. `--host 0.0.0.0`, ngrok, 터널, 포트포워딩, 공개 배포로 인터넷에 열지 않습니다.
- **승인된 JOB(`JOB_1~3`)만 보냅니다.** 웹에서 임의 좌표·DRL 코드·임의 명령을 로봇에 보내지 않습니다.
- **웹의 정지·`/api/clear`는 물리 E-Stop을 대신하지 않습니다.** E-Stop이 항상 우선입니다. 일반 DI/DO도 안전 회로를 대체하지 않습니다.
- **실물 로봇은 강사 승인·작업 공간 통제하에만** 사용합니다. 첫 실행은 낮은 속도로, E-Stop 위치를 확인하고 합니다. 연결 끊김 테스트는 로봇이 IDLE일 때만 합니다.
- **AI가 만든 코드는 실행 전에 읽어 봅니다.** AI 수정 전에는 백업(`git commit` 1줄 또는 폴더 복사), 수정 후에는 `git diff`와 실행 확인(3창: 터미널·F12·`/docs`)을 합니다 → `02_web/day10_vibe_basics/vibe_debug_card.md`.

---

## 6. 문제가 생기면

- 먼저 `docs/troubleshooting_report.md`(교안 부록 B 공통 트러블슈팅 가이드)에서 증상을 찾아봅니다.
- 웹 오류는 **어느 창에서 났는지**를 먼저 확인합니다: ① 터미널(서버 창) ② 브라우저 F12 Console·Network ③ http://localhost:8000/docs
- 오류 메시지는 **첫 줄을 원문 그대로** 복사해서 AI에게 "한 가지만" 고쳐 달라고 요청합니다. (`02_web/day11_debug/debug_prompt_examples.md`)
- `ModuleNotFoundError: No module named 'fastapi'` 가 나오면 `pip install -r 02_web/day14_service/requirements.txt` 를 다시 실행합니다.
- `Address already in use` 가 나오면 이미 8000 포트를 쓰는 서버가 있는 것입니다. `--port 8001`로 실행하고 화면(`robot_page.html`, `index.html`)의 주소도 함께 바꿉니다.
