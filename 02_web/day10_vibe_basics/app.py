# app.py — Day 10: 아주 작은 API 서버 (교육용)
# 실행: pip install fastapi uvicorn
#       uvicorn app:app --reload --port 8000
# 확인: http://localhost:8000/docs
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Day 10 작은 API 서버 (교육용)")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


@app.get("/api/hello")
def hello():
    return {"message": "안녕! 서버가 대답했어요"}
