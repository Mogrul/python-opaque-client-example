import logging

import opaque_ke_py as ke

from opaque_client.metaclass import Singleton

class Opaque(metaclass=Singleton):
    def __init__(self):
        self._logger = logging.getLogger("opaque")

        self.register = self.Register(self)
        self.login = self.Login(self)

    class Register:
        def __init__(self, parent: Opaque):
            self._logger = logging.getLogger("opaque.register")
            self._parent = parent

            self._username: str | None = None
            self._password: str | None = None

        def start(self, username: str, password: str) -> tuple[bytes, bytes]:
            start = ke.client_registration_start(password.encode("utf-8"))
            request = start.get_message()
            state = start.get_state()

            self._logger.info(f"Starting registration: {username}@{password}")
            self._username = username
            self._password = password

            return request, state

        def finish(self, state: bytes, response: bytes) -> bytes:
            if not self._password:
                return b""

            finish = ke.client_registration_finish(
                self._password.encode("utf-8"),
                state,
                response,
            )
            upload = finish.get_message()

            self._logger.info(f"Finished registration: {self._username}@{self._password}")

            self._username = None
            self._password = None

            return upload

    class Login:
        def __init__(self, parent: Opaque):
            self._logger = logging.getLogger("opaque.login")
            self._parent = parent

            self._username: str | None = None
            self._password: str | None = None

        def start(self, username: str, password: str) -> tuple[bytes, bytes]:
            start = ke.client_login_start(password.encode("utf-8"))
            request = start.get_message()
            state = start.get_state()

            self._logger.info(f"Starting login: {username}@{password}")
            self._username = username
            self._password = password

            return request, state

        def finish(self, state: bytes, response: bytes) -> tuple[bytes, bytes]:
            if not self._password:
                return b"", b""

            finish = ke.client_login_finish(
                self._password.encode("utf-8"),
                state,
                response,
            )
            upload = finish.get_message()
            session_key = finish.get_session_key()

            self._logger.info(f"Finished login: {self._username}@{self._password}")
            self._username = None
            self._password = None

            return upload, session_key