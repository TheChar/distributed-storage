from .hashing import hash_string

STORAGE_NODES = [
    'http://localhost:8001',
    'http://localhost:8002',
    'http://localhost:8003'
]

def get_placement(chunk_name:str) -> str:
    h = hash_string(chunk_name)
    pos = h % len(STORAGE_NODES)
    return STORAGE_NODES[pos]
