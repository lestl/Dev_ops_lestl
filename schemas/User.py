from pydantic import BaseModel
from typing import Optional

class User_Create(BaseModel): #post 리퀘스트 스키마 정의
    name: str
    email: str
    password: str
    age : Optional[int] = None
