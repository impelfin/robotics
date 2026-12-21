# 같은 `robot_backend.py` 안에서 `ROBOT_MODE`를 바꾸면 바뀌는 곳
| 단계 | `ROBOT_MODE=mock` (Day 12) | `ROBOT_MODE=real` (Day 13) |
|---|---|---|
| ① 연결 | connected=True 고정 (소켓 없음) | socket.connect((192.168.1.100, 20002)) + 연결 직후 STATUS로 STATE 확인 |
| ② 보내기 | time.sleep(5.0) 가짜 작업 | sock.sendall(("JOB_1\n").encode()) — 공통 표준 명령 |
| ③ 받기 | 자동 완료 처리 | sock.recv(1024) → RUNNING: / DONE: / ERR: / BUSY: 해석 |
| 화면·API·대기열 | /api/run, /api/status, /api/clear, busy 잠금, 요청 ID 로그, 타임아웃 ERROR | **완전히 동일** |
- 바꾸는 것은 코드 3곳이 아니라 **설정값 1개(`ROBOT_MODE`)**다. 나머지 안전 규칙(승인 JOB만, busy 잠금, 타임아웃 성공 가정 금지·자동 재시도 금지, 요청 ID+시간 로그, localhost 전용)은 두 모드가 같은 코드로 동작한다.
- 공통 표준 프로토콜 v1: 명령 `JOB_1~3`, `STATUS`, `EXIT` / 응답 `RUNNING:<JOB>`, `DONE:<JOB>`, `ERR:<CODE>`, `BUSY:<JOB>`, `STATE:<IDLE/BUSY/ERROR>`, `BYE`.
