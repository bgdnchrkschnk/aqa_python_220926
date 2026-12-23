import os
from dotenv import load_dotenv
load_dotenv()
import requests
from core.lessons.lesson_13.custom_logger import custom_logger


class BaseGoRESTApiClient:

    BASE_URL = os.getenv("GOREST_BASE_URL")

    def __init__(self):
        self._api_key = os.getenv("GOREST_TOKEN")
        self.session = requests.Session()
        self.authenticate()

    def authenticate(self):
        headers = {"Authorization": f"Bearer {self._api_key}"}
        self.session.headers.update(headers)

    def _get(self, endpoint) -> requests.Response:
        custom_logger.info(f"Sending GET request to {endpoint} with api_key={self._api_key}, url={endpoint}")
        return self.session.get(url=endpoint)

    def _post(self, endpoint, data: dict) -> requests.Response:
        custom_logger.info(f"Sending POST request to {endpoint} with api_key={self._api_key}, body={data}")
        return self.session.post(url=endpoint, json=data)
