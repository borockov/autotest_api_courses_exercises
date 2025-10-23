from clients.users.users_schema import CreateUserRequestSchema
from clients.users.public_users_client import get_public_users_client

from clients.authentications.authentications_client import get_authentication_client
from clients.authentications.authentications_schema import LoginRequestSchema

from clients.users.private_users_client import get_private_users_htt_client
from clients.private_http_builder import AuthenticationUserSchema
import pytest


@pytest.mark.regression
def test_register_and_login():
    user_client = get_public_users_client()
    auth_client = get_authentication_client()

    create_user_request = CreateUserRequestSchema()
    user_response = user_client.create_user_api(create_user_request)

    auth_request = LoginRequestSchema(email=create_user_request.email, password=create_user_request.password)
    auth_response = auth_client.login_api(auth_request)

    assert auth_response.status_code == 200
    assert "accessToken" in auth_response.json()["token"]


@pytest.mark.regression
def test_negative_password():
    user_client = get_public_users_client()
    auth_client = get_authentication_client()

    create_user_request = CreateUserRequestSchema()
    user_response = user_client.create_user_api(create_user_request)

    auth_request = LoginRequestSchema(email=create_user_request.email, password='123454')
    auth_response = auth_client.login_api(auth_request)

    assert auth_response.status_code == 401


@pytest.mark.regression
def test_create_double_user():
    user_client = get_public_users_client()
    auth_client = get_authentication_client()

    create_user_request = CreateUserRequestSchema()
    create_user_response = user_client.create_user_api(create_user_request)

    create_user_response2 = user_client.create_user_api(create_user_request)

    assert create_user_response2.status_code != 200


@pytest.mark.regression
def test_private_endpoint_access():
    user_client = get_public_users_client()
    auth_client = get_authentication_client()

    create_user_request = CreateUserRequestSchema()
    create_user_response = user_client.create_user_api(create_user_request)

    login_request = LoginRequestSchema(email=create_user_request.email, password=create_user_request.password)
    auth_response = auth_client.login_api(login_request)
    auth_user_schema = AuthenticationUserSchema(email=create_user_request.email, password=create_user_request.password)

    private_users_client = get_private_users_htt_client(auth_user_schema)

    get_user_me = private_users_client.get_user_me_api()

    print(get_user_me.json())
    assert get_user_me.status_code == 200
