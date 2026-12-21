# day11_debug — Day 11 실행·로그·API 응답으로 확인하고 고치기

| 파일 | 쓰임 |
| :--- | :--- |
| `bug_log.md` | 오류 일지 (증상 / 확인한 창 / 원인 / AI 요청 / diff 확인 / 고친 방법 / 재확인) |
| `test_checklist.md` | 내 웹서비스 테스트 체크리스트 |
| `debug_prompt_examples.md` | 좋은 오류 질문 예시 |

## 오류 재현 (Day 10의 `app.py`·`index.html`을 일부러 고쳐서 직접 만듭니다)

1. 경로 오타: `index.html`의 `fetch` 주소를 `http://localhost:8000/api/hell`로 바꾸고 클릭 → Network 404
2. 서버 꺼짐: 서버를 끄고 버튼 클릭 → Console `Failed to fetch`
3. 포트 충돌: 같은 8000 포트로 서버를 두 번 실행 → `Address already in use` (→ `--port 8001`로 바꾸고 `index.html` 주소도 수정)
4. CORS: `app.py`에서 `CORSMiddleware` 설정을 빼고 호출 → Console `blocked by CORS policy`

→ 고치기 전 백업(`git commit` 1줄 또는 폴더 복사) → 수정 후 `git diff` → 3창(터미널·F12·`/docs`)으로 재확인 → 결과를 `bug_log.md`에 기록합니다.
