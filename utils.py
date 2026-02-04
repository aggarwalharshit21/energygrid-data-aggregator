import hashlib
import time


TOKEN = "interview_token_123"


def get_timestamp():
    return str(int(time.time() * 1000))


def generate_signature(url, timestamp):
    raw = url + TOKEN + timestamp
    return hashlib.md5(raw.encode()).hexdigest()


def generate_serials():
    return [f"SN-{i:03d}" for i in range(500)]
