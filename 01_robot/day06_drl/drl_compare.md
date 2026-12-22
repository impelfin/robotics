# 블록 ↔ DRL 대응표
상수: DO_PICK = 1, DO_PLACE = 2, PULSE_SEC = 0.5, GRIP_CLOSE_WAIT_SEC = 2.0, GRIP_WAIT_SEC = 1.0

| 블록(원래 동작) | DRL 코드 | 한 줄 설명 |
|---|---|---|
| 이동(관절) | movej(HOME_POS, vel=60, acc=60) | 빠르게 이동 |
| 이동(직선) | movel(...) | 곧게 정밀 이동 |
| 그리퍼 닫기(파지) | set_digital_output(DO_PICK, 1) → wait(PULSE_SEC) → set_digital_output(DO_PICK, 0) → wait(GRIP_CLOSE_WAIT_SEC) | 1번 핀 0.5초 펄스 후 2.0초 대기 |
| 그리퍼 열기(해제) | set_digital_output(DO_PLACE, 1) → wait(PULSE_SEC) → set_digital_output(DO_PLACE, 0) → wait(GRIP_WAIT_SEC) | 2번 핀 0.5초 펄스 후 1.0초 대기 |
| 잠깐 기다리기 | wait(PULSE_SEC) | 0.5초 대기(펄스 폭) |

> **참고**: 위 `drl_compare.md`의 그리퍼 제어는 `module_motion.drl`과 같은 실기 검증 **0.5초 펄스 제어**다. 펄스 전에 반대 핀을 `0`으로 끄고(`set_digital_output(DO_PLACE, 0)` / `set_digital_output(DO_PICK, 0)`), `1`을 넣은 뒤 `wait(PULSE_SEC)`(0.5초) 뒤 `0`으로 끈다(ON 유지 방식이 아님).
