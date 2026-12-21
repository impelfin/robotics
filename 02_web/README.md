# 02_web — 모듈 8 (Day 9~15) 웹·바이브 코딩 실습 자료

모두 **내 PC(localhost)** 에서 실행합니다. 실물 로봇은 Day 13(그리고 Day 14의 강사 승인 실물 확인)에서 `ROBOT_MODE=real`로 바꿀 때만 필요합니다.

| 폴더 | Day | 내용 | 실행 명령 |
| :--- | :---: | :--- | :--- |
| `day09_structure/` | 9 | `hello_api.py`(최소 FastAPI 예제)와 구조 워크시트 5종 | `uvicorn hello_api:app --reload --port 8000` |
| `day10_vibe_basics/` | 10 | `app.py`, `index.html`, `prompt_template.md`, `vibe_debug_card.md` 등 | `uvicorn app:app --reload --port 8000` |
| `day11_debug/` | 11 | `bug_log.md`, `test_checklist.md`, `debug_prompt_examples.md` | Day 10 서버로 오류 4종을 직접 만들고 기록 |
| `robot_backend/` | 12~14 | `robot_backend.py`(단일 백엔드), `robot_page.html`(작은 웹페이지) | `uvicorn robot_backend:app --reload --port 8000` |
| `day12_mock/` | 12 | `queue_test.md` | `ROBOT_MODE=mock` (기본값) |
| `day13_bridge/` | 13 | `bridge_explained.md`, `live_test_log.md` | `ROBOT_MODE=real` 1줄 전환 |
| `day14_service/` | 14 | `service_templates.md`, `my_service_plan.md`, `requirements.txt`, `README_template.md` | `pip install -r requirements.txt` |
| `day15_wrap/` | 15 | `readme_checklist.md`, `feedback_note.md`, `retrospective.md` | README 최종 점검·피드백·회고 |

## 먼저 패키지 설치 (한 번만, 이 폴더에서)

```powershell
pip install -r day14_service/requirements.txt
```

(또는 `pip install fastapi uvicorn`)

> 서버는 `localhost`/`127.0.0.1`에서만 실행합니다. `--host 0.0.0.0`, ngrok, 터널 등으로 인터넷에 공개하지 않습니다.
> 비밀번호·토큰·API 키는 코드·프롬프트·README에 넣지 않습니다.
