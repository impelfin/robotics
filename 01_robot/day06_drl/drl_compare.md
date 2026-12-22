# 블록 ↔ DRL 대응표

| 블록(원래 동작) | DRL 코드 | 한 줄 설명 |
| :--- | :--- | :--- |
| 이동(관절) | `movej(HOME_POS, vel=60, acc=60)` | 관절 기준으로 빠르게 이동 |
| 이동(직선) | `movel(target, vel=50, acc=100)` | 직선으로 정밀 이동 |
| 대기 | `wait(1.0)` | 지정 시간(초) 대기 |
| 그리퍼 닫기(파지) | 아래 `PICK 펄스` 패턴 참고 | 1번 핀 0.5초 펄스 → 2.0초 대기 |
| 그리퍼 열기(해제) | 아래 `PLACE 펄스` 패턴 참고 | 2번 핀 0.5초 펄스 → 1.0초 대기 |

## 그리퍼 0.5초 펄스 제어 (실기 검증 패턴)

> ON 유지 방식이 아니라 **반대 핀을 먼저 `0`으로 끈 뒤, 대상 핀에 `1`을 0.5초 주고 다시 `0`으로 끄는** 펄스 제어입니다.

```python
DO_PICK = 1
DO_PLACE = 2
PULSE_SEC = 0.5
GRIP_CLOSE_WAIT_SEC = 2.0  # 닫기(파지) 후 대기
GRIP_WAIT_SEC = 1.0        # 열기(해제) 후 대기

# 그리퍼 닫기 (PICK)
set_digital_output(DO_PLACE, 0)
set_digital_output(DO_PICK, 1)
wait(PULSE_SEC)
set_digital_output(DO_PICK, 0)
wait(GRIP_CLOSE_WAIT_SEC)

# 그리퍼 열기 (PLACE)
set_digital_output(DO_PICK, 0)
set_digital_output(DO_PLACE, 1)
wait(PULSE_SEC)
set_digital_output(DO_PLACE, 0)
wait(GRIP_WAIT_SEC)
```
