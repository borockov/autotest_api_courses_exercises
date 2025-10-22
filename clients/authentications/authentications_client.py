from httpx import Response

from clients.api_client import APIClient
from clients.authentications.authentications_schema import LoginRequestSchema, LoginResponseSchema, \
    RefreshTokenRequestSchema, TokenSchema
from clients.public_http_builder import get_public_http_builder


class AuthenticationClient(APIClient):
    def login_api(self, request: LoginRequestSchema) -> Response:
        return self.post("/api/v1/authentication/login", json=request.model_dump(by_alias=True))

    def login(self, request: LoginRequestSchema) -> LoginResponseSchema:
        response = self.login_api(request)
        return LoginResponseSchema.model_validate_json(response.text)

    def refresh_api(self, request) -> Response:
        return self.post("/api/v1/authentication/refresh", json=request.model_dump(by_alias=True))

    def refresh(self, request: RefreshTokenRequestSchema) -> TokenSchema:
        response = self.refresh_api(request)
        return TokenSchema.model_validate_json(response.text)


def get_authentication_client() -> AuthenticationClient:
    return AuthenticationClient(client=get_public_http_builder())