import hashlib
from typing import BinaryIO

DEFAULT_ALGORITHM = "sha256"

#byte hashing
def hash_bytes(data: bytes, algorithm: str = DEFAULT_ALGORITHM) -> str:
    h = hashlib.new(algorithm=algorithm)
    h.update(data)
    return h.hexdigest()

#string hashing
def hash_string(text: str, algorithm: str = DEFAULT_ALGORITHM, encoding: str = "utf-8") -> str:
    return hash_bytes(text.encode(encoding=encoding), algorithm=algorithm)

#validate byte_hash
def validate_bytes(data: bytes, expected_hash: str, algorithm: str = DEFAULT_ALGORITHM) -> bool:
    return hash_bytes(data, algorithm=algorithm) == expected_hash