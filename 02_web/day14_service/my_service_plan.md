# 내 작은 웹서비스 기획 (이름: ____)

| 항목 | 내용 |
|---|---|
| 선택한 템플릿 (A/B/C 중 1개) | |
| 서비스 이름 | |
| 한 줄 설명 | |
| 완성할 기능 1개 (이것만 되면 완성) | |
| 완료 판정 (무엇이 보이면 완성인가) | |
| 버튼·동작 | |
| 로봇 JOB (JOB_1~3) | |
| 화면에 보여줄 결과 (요청 ID 포함) | |
| 있으면 좋음(나중에) | |
| 안전 확인 (busy·타임아웃·승인 JOB만) | [ ] busy 잠금  [ ] 타임아웃 시 상태 확인·자동 재시도 금지  [ ] 승인 JOB만 |

# 실행 순서 (다른 사람이 따라 할 수 있게)
1. pip install -r requirements.txt
2. uvicorn robot_backend:app --reload --port 8000   (기본 ROBOT_MODE=mock / 실물은 ROBOT_MODE=real 1줄 전환)
3. 브라우저에서 http://localhost:8000/docs 또는 화면 파일 열기
※ 서버는 localhost에서만 실행한다. 인터넷에 공개하지 않는다.
