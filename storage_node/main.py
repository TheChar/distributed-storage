from fastapi import FastAPI
import os
import dotenv

dotenv.load_dotenv()
STORAGE_DIR = os.getenv('STORAGE_DIR')

app = FastAPI()

@app.post('/store/{chunk_id}')
def store(chunk_id:str, data:bytes):
    path = os.path.join(STORAGE_DIR, chunk_id)
    with open(path, "wb") as f:
        f.write(data)
    return {"status": "ok"}

@app.get('/get/{chunk_id}')
def get(chunk_id:str):
    path = os.path.join(STORAGE_DIR, chunk_id)
    data = open(path, "rb").read()
    #validate_bytes(data) #TODO: Update this to actually throw an error if bytes returned are invalid
    return {
        "status": "ok",
        "data": data
    }