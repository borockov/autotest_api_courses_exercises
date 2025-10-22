from httpx import Response

from clients.users.users_schema import CreateUserResponseSchema, CreateUserRequestSchema
from clients.api_client import APIClient
from clients.public_http_builder import get_public_http_builder
class PublicUsersClient(APIClient):
    def create_user_api(self, request: CreateUserRequestSchema)-> Response:
        return self.post("/api/v1/users", json=request.model_dump(by_alias=True))

    def create_user(self, request: CreateUserRequestSchema) -> CreateUserResponseSchema:
        response = self.create_user_api(request)
        return CreateUserResponseSchema.model_validate_json(response.text)


def get_public_users_client():
    return PublicUsersClient(client=get_public_http_builder())