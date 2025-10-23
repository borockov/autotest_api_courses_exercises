from functools import lru_cache
from httpx import Client
from pydantic import BaseModel
from clients.authentications.authentications_client import get_authentication_client
from clients.authentications.authentications_schema import LoginRequestSchema


class AuthenticationUserSchema(BaseModel, frozen=True):
    email: str
    password: str


@lru_cache(maxsize=None)
def get_private_http_builder(user: AuthenticationUserSchema) -> Client:
    authentication_client = get_authentication_client()

    login_request = LoginRequestSchema(email=user.email, password=user.password)
    login_response = authentication_client.login(login_request)

    return Client(
        timeout=100,
        base_url="http://localhost:8000",
        headers={"Authorization": f"Bearer {login_response.token.access_token}"}
    )
