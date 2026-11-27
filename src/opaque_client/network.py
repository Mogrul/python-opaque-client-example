import base64
import logging

import requests

from opaque_client.util import serialise_bytes, deserialise_bytes

SERVER_URL = "http://127.0.0.1:5000"

class Network:
    def __init__(self):
        self._logger = logging.getLogger("network")
        self._client = requests.Session()

    def send_register_request(self, username: str, request: bytes) -> bytes:
        resp = self._client.post(
            SERVER_URL + "/register/start",
            json={
                "username": username,
                "request": serialise_bytes(request),
            }
        )

        resp.raise_for_status()

        return deserialise_bytes(resp.json()["response"])

    def send_register_response(self, username: str, response: bytes) -> bool:
        resp = self._client.post(
            SERVER_URL + "/register/finish",
            json={
                "username": username,
                "response": serialise_bytes(response),
            }
        )

        if resp.status_code != 200:
            return False

        return True

    def send_login_request(self, username: str, request: bytes) -> bytes:
        resp = self._client.post(
            SERVER_URL + "/login/start",
            json={
                "username": username,
                "request": serialise_bytes(request),
            }
        )

        resp.raise_for_status()

        return deserialise_bytes(resp.json()["response"])

    def send_login_response(self, username: str, response: bytes) -> bool:
        resp = self._client.post(
            SERVER_URL + "/login/finish",
            json={
                "username": username,
                "response": serialise_bytes(response),
            }
        )

        if resp.status_code != 200:
            return False

        return True