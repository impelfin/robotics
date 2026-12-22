# day08_practice — Day 8 통합 실습과 로봇-웹 연동 준비

| 파일 | 쓰임 |
| :--- | :--- |
| `robot_server_team.drl` | 팀별 표준 작업 카탈로그 템플릿 — 프로토콜은 공통 표준 v1 그대로, JOB의 물리 동작(좌표·순서·파지)만 팀별 수정 |
| `robot_web_contract_v1.md` | 로봇-웹 연동 계약서 v1 (Day 8 → Day 9 인수인계 템플릿, `docs/robot_web_contract_v1.md`와 같은 내용) |
| `scenario_template.md` | 팀 작업 시나리오 양식 |
| `test_log.md` | 연속 가동·예외 테스트 로그 (JOB_1 5회) |

## 실행
1. Day 7과 같이 로봇에서 `robot_server_team.drl` 하나만 실행합니다 (Day 6 `module_motion.drl`의 실기 검증 상수·`pick_and_place` 함수가 파일 안에 포함된 단독 실행본).
2. 같은 프로토콜(`JOB_1~3`, `STATUS`, `RUNNING`/`DONE`/`ERR`/`BUSY`)을 지키고, 계약서 v1을 채워 Day 9로 넘깁니다.
