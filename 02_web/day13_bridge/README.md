# day13_bridge — Day 13 실물 두산 로봇(`192.168.1.100`)과 연결하기

| 파일 | 쓰임 |
| :--- | :--- |
| `bridge_explained.md` | 같은 `robot_backend.py`에서 `ROBOT_MODE`를 바꾸면 바뀌는 내부 동작 (Mock ↔ 실물) |
| `live_test_log.md` | 실물 연동 테스트 로그 (`ROBOT_MODE=real`) |

## 실행 (로봇에서 `robot_server_team.drl` 실행 중, `../robot_backend`에서)

```powershell
cd ../robot_backend
$env:ROBOT_MODE="real"; uvicorn robot_backend:app --reload --port 8000   # PowerShell (macOS/Linux: ROBOT_MODE=real uvicorn ...)
```

→ `/api/status`에서 `mode: "REAL"`, `connected: true`, `state: "IDLE"` 확인 → `JOB_1` 1회 저속 실행 → 결과를 `live_test_log.md`에 기록 → 끝나면 `ROBOT_MODE`를 `mock`으로 되돌립니다.
→ **E-Stop 위치·작업 공간 비우기·강사 입회·낮은 속도 첫 실행**. 타임아웃 시 성공으로 가정하지 않고 자동 재시도하지 않습니다.
