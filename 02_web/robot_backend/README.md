# robot_backend — Day 12~14 공통 단일 백엔드 (`ROBOT_MODE=mock/real`)

| 파일 | 쓰임 |
| :--- | :--- |
| `robot_backend.py` | FastAPI 단일 백엔드. `ROBOT_MODE` 값 1개만 바꾸면 가짜(Mock) ↔ 실물(Real) 전환 (파일 교체 없음) |
| `robot_page.html` | `JOB_1~3` 버튼과 모드·연결·상태·로그를 보여주는 작은 웹페이지 (Mock/실물 공용) |

## 실행 (이 폴더에서)

```powershell
pip install -r ../day14_service/requirements.txt
uvicorn robot_backend:app --reload --port 8000        # 기본 ROBOT_MODE=mock (실물 로봇은 움직이지 않음)
```

→ 브라우저에서 `robot_page.html`을 열고, API 확인은 http://localhost:8000/docs 에서 합니다.

## 실물 로봇으로 바꿀 때 (`ROBOT_MODE=real` 1줄 전환)

```powershell
$env:ROBOT_MODE="real"; uvicorn robot_backend:app --reload --port 8000   # PowerShell
```

```bash
ROBOT_MODE=real uvicorn robot_backend:app --reload --port 8000            # macOS/Linux
```

→ 또는 `robot_backend.py`의 `ROBOT_MODE = os.environ.get("ROBOT_MODE", "mock")`에서 `"mock"`만 `"real"`로 바꿔 저장합니다.
→ **E-Stop 위치·작업 공간 확인, 강사 입회, 낮은 속도 첫 실행**일 때만. 로봇에서 `robot_server_team.drl`이 실행 중이어야 연결됩니다(`192.168.1.100:20002`). 끝나면 `mock`으로 되돌립니다.

- API 3개: `POST /api/run`(`{"job_id":"JOB_1"}`), `GET /api/status`, `POST /api/clear`
- 같은 JOB 중복 요청은 `BUSY`로 거부, 타임아웃·연결 끊김은 `ERROR`(성공 여부 미확인)·자동 재시도 없음 → `/api/status`로 확인 후 강사 승인으로 `/api/clear`
- `--port 8000`이 이미 쓰이고 있으면 `--port 8001`로 실행하고 `robot_page.html`의 `API` 주소도 함께 바꿉니다.
- 서버는 localhost 전용입니다. 인터넷에 공개하지 않습니다.
