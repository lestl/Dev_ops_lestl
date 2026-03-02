from fastapi import FastAPI, Depends
from db.db import get_db
from schemas.User import User_Create
import os
from dotenv import load_dotenv
from models import User

load_dotenv()  # .env 파일에서 환경 변수 로드

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/data/{user_id}")
async def read_item(user_id: int, db = Depends(get_db)):
    user = await db.get(User, user_id)
    
    if user:
        return f"유저 정보 {user}"
    else:
        return "유저를 찾을 수 없습니다."
    
@app.post("/data/")
async def create_user(User_in: User_Create, db = Depends(get_db)):
    new_user = User(name=User_in.name, email=User_in.email, password=User_in.password, age=User_in.age)
    db.add(new_user)
    await db.commit()
    
    await db.refresh(new_user)
    return {"message": "Data created successfully", "body": new_user}
        
