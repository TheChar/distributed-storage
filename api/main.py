from fastapi import FastAPI, UploadFile
from ..shared.chunking import chunk_file
from ..shared.placement import get_placement
from ..metadata.db import create_file
import requests

app = FastAPI()

@app.post('/upload/{file_name}')
async def upload(file_name:str, data:UploadFile):
    chunks = chunk_file(data)
    for chunk in chunks.items():
        placement = get_placement(chunk[0])
        requests.post(f'{placement}/store/{chunk[0]}', data=chunk[1])
    create_file(file_name, [chunk[0] for chunk in chunks.items()])

    