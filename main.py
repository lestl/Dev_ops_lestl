from fastapi import FastAPI, Depends
from dummy.dummy_data import DummyData
from db.csv_open import read_csv

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/data/{dummy_id}")
def read_item(dummy_id: int, data = Depends(read_csv)):
    return data
