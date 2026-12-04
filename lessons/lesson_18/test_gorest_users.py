import os
from unittest import TestCase
import requests
from lessons.lesson_18.data_provider import get_test_gorest_user
from lessons.lesson_18.gorest_api.users_api_client import UsersApiClient

class TestGorestUsers(TestCase):

    def test_create_user_positive(self):
        """
        Test creating a user and validating a response
        """
        users_api_client = UsersApiClient()
        test_user_payload: dict = get_test_gorest_user()
        response: requests.Response = users_api_client.create_user(test_user_payload)
        response_dict: dict = response.json()


        assert response.status_code == 201, f"Expected Status Code: 201 but got {response.status_code}, body={response.text}"
        assert "id" in response_dict.keys()
        assert test_user_payload.items() <= response_dict.items()
        assert response_dict.get("id")


        # response.ok: bool - status code in 200x
        # response.status_code: int - status code
        # response.content: bytes - response body in bytes
        # response.url: str - response url
        # response.text: str - response body text string
        # response.headers: dict - response headers

