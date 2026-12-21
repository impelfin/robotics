# 전체 구조 한 장 요약
1. 브라우저(화면) — 버튼을 누르면 PC 단일 백엔드(robot_backend.py)에 요청(HTTP + JSON)
2. PC 단일 백엔드(FastAPI) — 요청을 접수하고 대기열에 넣음. ROBOT_MODE=mock이면 가짜 로봇, real이면 아래 소켓 통신
3. (real) 로봇 소켓 통신 — 대기열에서 하나씩 꺼내 공통 표준 명령(JOB_x\n)을 보냄(TCP 소켓). 연결 시 STATUS로 상태 확인
4. 로봇(DRL: robot_server_team.drl) — JOB 실행 → RUNNING / DONE / ERR / BUSY 응답, STATUS → STATE:... 응답
5. PC 백엔드 — 응답을 상태·로그에 기록 → 브라우저가 다시 읽어 화면에 표시
※ 브라우저는 로봇에 직접 연결할 수 없다 → 중간 통역사(백엔드)가 필요하다.
