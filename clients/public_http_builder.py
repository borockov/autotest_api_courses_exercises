from httpx import Client


def get_public_http_builder() -> Client:
    return Client(timeout=100,base_url="http://localhost:8000")