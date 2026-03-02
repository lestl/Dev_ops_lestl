from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
import dotenv
import os

dotenv.load_dotenv()

# 접속 정보 구성: 사용자:비밀번호@호스트/데이터베이스명
DATABASE_URL = f"mysql+aiomysql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"

# 비동기 MySQL 엔진 생성
engine = create_async_engine(DATABASE_URL, echo=True, pool_pre_ping=True)

# 비동기 세션 생성
AsyncSessionLocal = sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)

Base = declarative_base()

# FastAPI에서 사용할 의존성 주입 함수
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
        await session.commit()