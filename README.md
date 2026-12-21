# SecurityMonitoringAIAgent
# 파일 아키텍쳐
```
📂 project/
 ├── 📂 core/          
 │   ├──  __init__.py  
 │   ├── models.py         # LLM 모델 정의 
 │   ├── repository.py     # SEARCH 등으로 DB안에서 원하는 데이터(청크) 찾아오기
 │   ├── service.py        # 실제 @route.get, @route.post가 실행되는 파일
 ├── 📂 routers/          # 라우터 관련 폴더
 │   ├──  __init__.py
 │   ├── routers.py        # @route.get, @route.post를 선언하되, Depends 의존을 사용해 실제 실행은 service.py에서 실행하게 함.  
 ├── 📂 dependencies/     # 의존성 폴더
 │   ├──  __init__.py
 │   ├── dependency.py     # app.py와 route.py 사이의 의존성 담당(추상화 즉, 코드가 수정되어도 다른 파일의 상세 코드까지 수정할 필요 없게해줌)
 ├── 📂 database/         # DB관련 폴더   
 │   ├──  __init__.py 
 │   ├── database.py       # CREATE, INSERT INTO같은 쿼리문을 모아놓은 파일
 ├─ main.py                # FastAPI 실행만을 위해 존재
 ├─ __init__.py            # DB설정을 담은 파일

```
# 실행 방법
```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -r requiremets.txt
```