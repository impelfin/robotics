# hello_api.py — Day 9: 내 PC에서 웹서버가 살아 있는지 눈으로 확인하는 최소 예제
# 실행: pip install fastapi uvicorn
#       uvicorn hello_api:app --reload --port 8000
# 브라우저: http://localhost:8000/  ,  http://localhost:8000/docs
from datetime import datetime

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Day 9 Hello API (교육용)")


@app.get("/")
def root():
    return {"message": "내 웹서버가 살아 있어요!"}


@app.get("/api/time")
def server_time():
    return {"server_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}


class EchoRequest(BaseModel):
    text: str = "안녕"


@app.post("/api/echo")
def echo(req: EchoRequest):
    # 받은 내용을 그대로 돌려준다 (요청 → 응답 흐름 연습)
    return {"you_sent": req.text, "server_says": f"받았어요: {req.text}"}
