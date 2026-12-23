import requests

from core.lessons.lesson_18.gorest_api.base_api_client import BaseGoRESTApiClient


class UsersApiClient(BaseGoRESTApiClient):

    ENDPOINT = "/users"

    def __init__(self):
        super().__init__()

    def create_user(self, user) -> requests.Response:
        endpoint = self.BASE_URL + self.ENDPOINT
        return self._post(endpoint, user)
