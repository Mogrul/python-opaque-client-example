from opaque_client.logger import configure_logger
from opaque_client.network import Network
from opaque_client.opaque import Opaque


def main():
    configure_logger()
    opaque = Opaque()
    network = Network()

    username = "Karl"
    password = "karl12345"

    # Register
    request, state = opaque.register.start(username, password)
    response = network.send_register_request(username, request)

    request = opaque.register.finish(state, response)
    response = network.send_register_response(username, request)

    if response:
        print("Registered")

    else:
        print("Not registered")
        return

    # Login
    request, state = opaque.login.start(username, password)
    response = network.send_login_request(username, request)

    request, session_key = opaque.login.finish(state, response)
    response = network.send_login_response(username, request)

    if response:
        print("Logged in")

    else:
        print("Not logged in")


if __name__ == "__main__":
    main()