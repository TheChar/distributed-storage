import sqlite3
from sqlite3 import Row

conn = sqlite3.connect("metadata.db")

conn.execute("""
CREATE TABLE IF NOT EXISTS files (
    file_id INTEGER PRIMARY KEY,
    name TEXT UNIQUE
);
             
CREATE TABLE IF NOT EXISTS chunks (
    chunk_id TEXT,
    chunk_index INTEGER,
    file_id INTEGER REFERENCES files(file_id),
    CONSTRAINT uq_chunkindex_fileid UNIQUE (chunk_index, file_id),
)
""")

def create_file(file_name:str, chunk_data:list):
    with conn.cursor(factory=Row) as cur:
        cur.execute(f"INSERT INTO files (name) VALUES ({file_name})")
        fid = cur.lastrowid()
        for idx, chunk in enumerate(chunk_data):
            cur.execute(f"INSERT INTO chunks (chunk_id, chunk_index, file_id) VALUES ({chunk}, {idx}, {fid})")
    conn.commit()
