# day12_mock — Day 12 가짜(Mock) 로봇으로 로봇-웹 연동 흉내 내기

| 파일 | 쓰임 |
| :--- | :--- |
| `queue_test.md` | 대기열·busy 잠금 테스트 기록 양식 (`ROBOT_MODE=mock`) |

## 실행 (실물 로봇 불필요, `../robot_backend`에서)

```powershell
cd ../robot_backend
uvicorn robot_backend:app --reload --port 8000     # 기본 ROBOT_MODE=mock
```

→ `robot_page.html`에서 `JOB_1`을 연달아 두 번 눌러 두 번째가 `BUSY`로 거부되는지, `JOB_1→JOB_2→JOB_3`이 5초씩 순서대로 처리되는지 확인하고 `queue_test.md`에 기록합니다. 요청 ID·시간은 `/api/status`의 `logs`에서 확인합니다.
