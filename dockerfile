FROM python:3.14-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

EXPOSE 8000
# 단순 명명

#CMD ["uvicorn", "main:app", "--port", "8000", "--host", "0.0.0.0"]
# 이제 docker compose에서 명령어를 지정하므로 CMD는 필요 없습니다. 제거