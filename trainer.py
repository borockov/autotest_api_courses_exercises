from clients.authentications.authentications_client import get_authentication_client
from clients.authentications.authentications_schema import LoginRequestSchema
from clients.users.public_users_client import get_public_users_client
from clients.users.users_schema import CreateUserRequestSchema


user_client = get_public_users_client()
create_user_request = CreateUserRequestSchema()
user_client_response = user_client.create_user_api(create_user_request)
print(user_client_response.json())

auth_client = get_authentication_client()
login_request = LoginRequestSchema(email=create_user_request.email, password=create_user_request.password)

auth_client_response = auth_client.login_api(login_request)
print(auth_client_response.status_code)
print(auth_client_response.json())
