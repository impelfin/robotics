# day07_comm — Day 7 TCP/IP 소켓 통신과 원격 제어

| 파일 | 쓰임 |
| :--- | :--- |
| `robot_server.drl` | 로봇에서 실행하는 소켓 서버 (공통 표준 프로토콜 v1: `JOB_1~3`, `STATUS`, `EXIT`) |
| `pc_client.py` | PC에서 실행하는 Python 클라이언트 (첫 응답 5초 / 작업 완료 대기 30초, 자동 재시도 없음) |
| `protocol_v1.md` | 로봇 소켓 프로토콜 v1 메모 (전원 공통, 팀별 변경 금지 — `docs/protocol_v1.md`와 같은 내용) |
| `lab7_failure_case.md` | Day 7 소켓 실패 사례 1개 기록 양식 |

## 실행
1. 로봇(DART-Platform)에서 `robot_server.drl` 하나만 실행합니다 (Day 6 `module_motion.drl`의 실기 검증 상수·`pick_and_place` 함수가 파일 안에 포함된 단독 실행본). (포트 20002는 교육용 예시)
2. 실습 PC에서 `python pc_client.py` 실행 → `JOB_1` / `STATUS` / `EXIT` 입력. (Python 3.10 이상, 추가 패키지 없음)
3. 타임아웃·연결 끊김이 나면 성공으로 가정하지 말고 상태를 확인합니다. 같은 모션 명령을 자동으로 다시 보내지 않습니다.
