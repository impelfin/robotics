# 좋은 오류 질문 예시 (오류 메시지를 그대로 붙여넣기)
- CORS: "브라우저 콘솔에 'Access to fetch ... has been blocked by CORS policy'가 나와. app.py에서 어떻게 고쳐?"
- 포트 충돌: "터미널에 'OSError: [Errno 98] Address already in use'가 나와. 8000 대신 8001로 실행하도록 바꾸고 index.html의 주소도 함께 고쳐 줘."
- 서버 꺼짐: "버튼을 눌러도 아무 반응이 없고 Console에 'Failed to fetch'가 나와. 서버가 꺼져 있을 때와 켜져 있을 때를 구분해 안내 문구가 보이게 고쳐 줘."
- 없는 API: "Network에서 404가 나고 /docs에 이 경로가 없어. 네가 말한 `/api/...`가 실제로 app.py에 정의되어 있는지 확인하고, 실행되는 코드로 고쳐 줘."
- 수정 범위 확인: "`git diff`에 요청하지 않은 파일이 바뀌었어. 이 변경을 되돌리고 방금 요청한 한 가지만 다시 적용해 줘."
- 나쁜 예: "안 돼요 고쳐 주세요" (무엇이, 어디서, 어떤 메시지인지 없음)
