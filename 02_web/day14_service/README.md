# day14_service — Day 14 내 작은 웹서비스 완성하고 다듬기

| 파일 | 쓰임 |
| :--- | :--- |
| `service_templates.md` | 템플릿 A(3버튼 실행기) / B(선택 실행기) / C(작업 기록기) — **1개만 선택** |
| `my_service_plan.md` | 내 작은 웹서비스 기획 (템플릿·완성 기능 1개·완료 판정) |
| `requirements.txt` | 필요 패키지 (`fastapi`, `uvicorn`) |
| `README_template.md` | 내 서비스 README 양식 |

## 실행

```powershell
pip install -r requirements.txt
cd ../robot_backend
uvicorn robot_backend:app --reload --port 8000     # 기본 ROBOT_MODE=mock
```

→ 템플릿 1개를 고르고 **기능 1개만** 완성합니다. 화면은 `../robot_backend/robot_page.html`을 바탕으로 다듬습니다.
