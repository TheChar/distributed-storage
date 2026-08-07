from .hashing import hash_bytes

CHUNK_SIZE = 8 * 1024 * 1024 #8 MB

def chunk_file(data:bytes, chunk_size:int = CHUNK_SIZE) -> dict:
    res = {}
    for chunk in range(0, len(data), chunk_size):
        chunk_hash = hash_bytes(chunk)
        res[chunk_hash] = chunk
    return res
