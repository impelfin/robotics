# 01_robot — 모듈 7 (Day 2~8) 로봇 실습 자료

실물 두산 협동로봇(`192.168.1.100`)과 DART-Platform/Studio가 있어야 실행되는 예제입니다.
로봇이 없어도 파일을 열어 읽을 수 있고, DRL(`*.drl`)은 **DART-Studio 오프라인 프로젝트**에 넣어 문법을 미리 확인할 수 있습니다.

| 폴더 | Day | 내용 |
| :--- | :---: | :--- |
| `day02_coordinate/` | 2 | `coordinate_record.md` — Payload·TCP·User 좌표 기록표 |
| `day03_motion/` | 3 | `cycle_time_log.md` — 사이클 타임 비교표·Pallet 3×3 메모 |
| `day04_gripper/` | 4 | `gripper_setup.md`, `io_map.md`, `io_interlock_pseudo.md` |
| `day05_force/` | 5 | `force_safety_checklist.md`, `force_params.md` |
| `day06_drl/` | 6 | `module_motion.drl` (DRL 함수 1개), `drl_compare.md` |
| `day07_comm/` | 7 | `robot_server.drl`, `pc_client.py`, `protocol_v1.md`, `lab7_failure_case.md` |
| `day08_practice/` | 8 | `robot_server_team.drl`, `robot_web_contract_v1.md`, `scenario_template.md`, `test_log.md` |

## 실행 순서 (요약)
1. Day 6~8 DRL(`*.drl`)은 로봇 프로젝트(또는 DART-Studio 오프라인 프로젝트)에 넣어 실행합니다. `robot_server*.drl`은 같은 프로젝트에 `module_motion.drl`의 `pick_and_place` 함수가 있어야 합니다.
2. Day 7 `pc_client.py`는 로봇에서 `robot_server.drl`을 실행한 뒤 실습 PC에서 `python pc_client.py`로 실행합니다 (Python 3.10 이상, 추가 패키지 없음).
3. 실물 로봇은 **강사 승인 · E-Stop 위치 확인 · 작업 공간 비우기 · 저속 첫 실행**을 지킵니다. 타임아웃·연결 끊김 시 성공으로 가정하지 않고 자동 재시도하지 않습니다.
