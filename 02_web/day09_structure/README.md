# day09_structure — Day 9 로봇과 웹서비스가 만나는 방법 (전체 구조 이해)

| 파일 | 쓰임 |
| :--- | :--- |
| `hello_api.py` | 내 PC에서 웹서버가 살아 있는지 눈으로 확인하는 최소 FastAPI 예제 |
| `demo_first_worksheet.md` | 첫 30분 완성 예시 데모 관찰표 |
| `my_robot_api_map.md` | 내 로봇의 API 대응표 (Day 8 계약서 → 웹 요청 대응표) |
| `flow_worksheet.md` | 가장 작은 웹-로봇 연결 지도 |
| `concepts_cards.md` | 오늘의 용어 6개 |
| `architecture_overview.md` | 전체 구조 한 장 요약 |

## 실행 (이 폴더에서)

```powershell
pip install fastapi uvicorn
uvicorn hello_api:app --reload --port 8000
```

`Makefile`이 있으니 의존성을 설치한 뒤에는 짧게 실행할 수 있습니다 (기본 타깃 `all`).

```bash
make    # = uvicorn hello_api:app --reload --port 8000
```

→ 브라우저에서 http://localhost:8000/ 과 http://localhost:8000/docs 를 확인합니다 (서버 끄기는 Ctrl+C).
