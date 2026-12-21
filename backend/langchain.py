from pydantic import BaseModel
import psycopg
from dotenv import load_dotenv
import os
from openai import OpenAI
from langgraph.graph import StateGraph, START, END, MessagesState
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI



#openai api키 가져오기
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

class State(MessagesState):
    question : str
    vec : str
    result : str

# postgreSQL 연결 위한 함수
def get_db_connection():
    return psycopg.connect(
        host = os.getenv("DB_HOST"), 
        port = os.getenv("DB_PORT"),
        dbname = os.getenv("DB_NAME"),
        user = os.getenv("DB_USER"),
        password = os.getenv("DB_PASSWORD")
    )


def question_vector(question: State):
    conn = get_db_connection()
    cur = conn.cursor()
    client = OpenAI(api_key=api_key)
    model_id = "text-embedding-ada-002"

    # 1. 질문 벡터화 (리스트 형태로 꺼냄)
    question_em = client.embeddings.create(input=question.question, model=model_id)
    vec = question_em.data[0].embedding
    return {"embeddingQuestion" : vec}

def findInDatabase():
    # 2. pgvector <=> 연산자로 가장 비슷한 top5 조회
    # 아래 테이블명(documents), 내용 컬럼(content), 벡터 컬럼(embedding)은 본인 DB에 맞게 수정
    question_vector.cur.execute(
        """
        SELECT no, chunk_content
        FROM chunk_table
        ORDER BY embedding <=> %s::vector
        LIMIT 5
        """,
        (question_vector.vec,),
    )
    result = question_vector.cur.fetchall()
    return {"result" : result}

def response(result : State, question : State):
    response = question_vector.client.responses.create(
        model=ChatOpenAI(
            model="gpt-6.3-astra",
            max_token = 150), 
        input=[
            {"role": "user", "content": f"{question.question}"},
            {"role": "user", "content": f"[질문]\n{result}"},
            ]
        )
    question_vector.cur.close()
    question_vector.conn.close()
    print(response)
    return {"resopnse" : response}

graph = StateGraph(State)
# node명 ask_llm에 las_llm 함수 정의
graph.add_node("question", question_vector)
graph.add_node("DB", findInDatabase)
graph.add_node("response", response)
# 시작 노드 정의
graph.add_edge(START, "question")
graph.add_edge("question" ,"DB")
graph.add_edge("DB", "response")
# 종료 노드 정의
graph.add_edge("response", END)
# 빌더된 것을 실해아 가능 객체로 변환
app = graph.compile()
result = app.invoke({"question" : "파이썬이 뭐야?"})
print(result)