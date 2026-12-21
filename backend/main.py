from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import psycopg
import openai
from typing import List
import uvicorn
from dotenv import load_dotenv
import os
from glob import glob
import query
from openai import OpenAI

#openai api키 가져오기
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

#api 제작을위한 프레임워크 가져오기
app = FastAPI()

# postgreSQL 연결 위한 함수
def get_db_connection():
    return psycopg.connect(
        host = os.getenv("DB_HOST"), 
        port = os.getenv("DB_PORT"),
        dbname = os.getenv("DB_NAME"),
        user = os.getenv("DB_USER"),
        password = os.getenv("DB_PASSWORD")
    )

class TextData(BaseModel):
    question : str

@app.get("/")

@app.post("/")
def qu(question: TextData):
    conn = get_db_connection()
    cur = conn.cursor()
    client = OpenAI(api_key=api_key)
    model_id = "text-embedding-ada-002"

    # 1. 질문 벡터화 (리스트 형태로 꺼냄)
    question_em = client.embeddings.create(input=question.question, model=model_id)
    vec = question_em.data[0].embedding
    # 2. pgvector <=> 연산자로 가장 비슷한 top5 조회
    # 아래 테이블명(documents), 내용 컬럼(content), 벡터 컬럼(embedding)은 본인 DB에 맞게 수정
    cur.execute(
        """
        SELECT no, chunk_content
        FROM chunk_table
        ORDER BY embedding <=> %s::vector
        LIMIT 5
        """,
        (vec,),
    )
    result = cur.fetchall()
    response = client.responses.create(
        model="gpt-6.3-astra", 
        input=[
            {"role": "user", "content": f"[질문]\n{question.question}"},
            {"role": "user", "content": f"{result}"},
            ]
        )
    cur.close()
    conn.close()
    return response


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", reload=True)