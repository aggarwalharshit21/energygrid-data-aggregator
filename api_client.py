import time
import requests
from utils import get_timestamp, generate_signature


BASE_URL = "http://localhost:3000"
ENDPOINT = "/device/real/query"

HEADERS = {
    "Content-Type": "application/json"
}


class EnergyGridClient:

    def __init__(self):
        self.last_request = 0

    def _wait_rate_limit(self):
        now = time.time()

        diff = now - self.last_request

        if diff < 1:
            time.sleep(1 - diff)

        self.last_request = time.time()

    def send_batch(self, batch, retries=3):

        url = BASE_URL + ENDPOINT

        for attempt in range(retries):

            self._wait_rate_limit()

            timestamp = get_timestamp()
            signature = generate_signature(ENDPOINT, timestamp)

            headers = {
                **HEADERS,
                "timestamp": timestamp,
                "signature": signature
            }

            payload = {
                "sn_list": batch
            }

            try:
                response = requests.post(
                    url,
                    json=payload,
                    headers=headers,
                    timeout=5
                )

                if response.status_code == 200:
                    return response.json()["data"]

                if response.status_code == 429:
                    time.sleep(2)
                    continue

                if response.status_code == 401:
                    raise Exception("Invalid Signature")

            except Exception as e:
                if attempt == retries - 1:
                    raise e

                time.sleep(2)

        return []
