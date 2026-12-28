# day10_vibe_basics — Day 10 바이브 코딩 첫걸음

| 파일 | 쓰임 |
| :--- | :--- |
| `prompt_template.md` | 프롬프트 4요소 템플릿 (맥락·요구·제약·확인 방법) |
| `vibe_debug_card.md` | 1페이지 검증 체크카드 — 백업 → 기능 1개만 요청 → 3창 확인 → 재확인 |
| `ai_edit_checklist.md` | AI 코드 수정 전후 안전 체크리스트 |
| `app.py` | 강사 참고용 최소 API 서버 (`/api/hello`) |
| `index.html` | 강사 참고용 최소 예제 페이지 (버튼 → `/api/hello` 호출 → 화면 표시) |
| `prompt_log.md` | 바이브 코딩 프롬프트 로그 |

## 실행 (이 폴더에서)

```powershell
pip install fastapi uvicorn
uvicorn app:app --reload --port 8000
```

`Makefile`이 있으니 의존성을 설치한 뒤에는 짧게 실행할 수 있습니다 (기본 타깃 `all`).

```bash
make    # = uvicorn app:app --reload --port 8000
```

→ `index.html`을 브라우저로 열고 버튼을 클릭합니다. API 확인은 http://localhost:8000/docs
