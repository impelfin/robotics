# 내 로봇의 API 대응표 (Day 8 계약서 → 웹 요청 대응표)
| 웹 요청 이름 | HTTP 방식·경로 (예) | 로봇에 보낼 문자열 | 로봇 응답 | 화면에 보여줄 것 |
|---|---|---|---|---|
| JOB_1 실행 | POST /api/run (job_id=JOB_1) | "JOB_1\n" | RUNNING:JOB_1 → DONE:JOB_1 | "JOB_1 완료" |
| JOB_2 실행 | POST /api/run (job_id=JOB_2) | "JOB_2\n" | RUNNING:JOB_2 → DONE:JOB_2 | "JOB_2 완료" |
| JOB_3 실행 | POST /api/run (job_id=JOB_3) | "JOB_3\n" | RUNNING:JOB_3 → DONE:JOB_3 | "JOB_3 완료" |
| 같은 JOB 중복 | POST /api/run (job_id=JOB_x) | (로봇에 보내지 않음 — 백엔드 busy 잠금) | 백엔드가 BUSY로 거부 | "이미 실행 중" 안내 |
| 상태 보기(웹) | GET /api/status | (로봇에는 보내지 않음) | - | 연결 여부·모드·작업 상태·최근 로그 |
| 로봇 상태 조회 | (백엔드 연결 시 자동) | "STATUS\n" | STATE:IDLE / STATE:BUSY / STATE:ERROR | (로그에 남김) |
