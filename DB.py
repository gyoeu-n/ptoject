import psycopg2
from database import Databases

class DataBase(DataBase):

    # 데이터 연결
    # __init__ : 초기화 메소드
    def __init__(self):  # DataBase 클래스가 다루고자 하는 변수 정의 함수
        #d db : Psycopg2에 연결(여러 인자로 전달)
        self.db = psycopg2.connect(host='localhost', dbname='project', user='user', password='project', port = 5432)
        
        # 명령어 처리
        # cursor : DB연결을 통해 SQL문장 실행/결과 가져오는 작업(= 부르기)
        # => SQL 문장을 가져와 cursor에 저장
        self.cursor = self.db.cursor()

    # __del__ : 소멸 메서드
    def __del__(self):
        self.db.close()         # db 닫기
        self.cursor.close()     # cursor 닫기


    #SQL 명령어 처리 => execute
    def execute(self, query, args={}):
        self.cursor.execute(query, args)
        row = self.cursor.fetchall()    #fetchall() : 결과 가져오기
        return row

    # 커밋(: 변경사항 최종적으로 DB에 반영)
    def commit(self):
        self.cursor.commit()

# CRUD 구현
class CRUD:
    # 생성(INSERT문)
    # 인자값: 스키마:schema, 테이블:table, 칼럼:colum, 데이터:data
    # 스키마 > 테이블 > 데이터
    def insertDB(self, schema, table, colum, data):
        # 
        sql = " INSERT INTO {schema}.{table}({colum}) VALUES '({data}');".format(schema=schema, table=table, colum=colum, data=data)
        # 에러 예외문(에러의 상세 원인값 파악(Exeption) 위해 사용)
        try: 
            self.cursor.excute(sql)
            self.db.commit()
        except Exception as e:
            print(" insert DB ", e)

    # 읽기(SELECT문)
    def readDB(self, schema, table, colum):
        sql = " SELECT {colum} from {schma}.{table}".format(colum=colum, schema=schema, table=table)
        try:
            self.cusor.excute(sql)
            result = self.db.fetchall()
        except Exception as e:
            print(" read DB", e)

        return result

    #업데이트(update문)
    # condition : 조건
    def updateDB(self, schema, table, colum, value, condition):
        sql = " UPDATE {schema}.{table} SET {colum}='{value}' WHERE {colum} = '{condition}'".format(schema=schema, table=table, colum=colum, value=value, condition=condition)
        try:
            self.cursor.excute(sql)
            self.db.commit()
        except Exception as e:
            print("update DB ", e)

    # 삭제(delete문)
    def deleteDB(self, schema, table, condition):
        sql = "delete from {schema}.{table} where {condition};".format(schema=schema, table=table, condition=condition)
        try : 
            self.cursor.ececute(sql)
            self.db.commit()
        except Exception as e:
            print(" delete DB ", e)

    # 현 파일이 시작점(파일)이 맞는지 확인하는 작업
if __name__ == '__main__':
    db = CRUD()
    db.insertDB(schema="test", table="table1", colum='ID', data="테스트")
    print(db.readDB(schema="test", table="table1", colum='ID'))
    db.updateDB(schema="test", table="table1", colum='ID', data="테스트")