from clients.authentications.authentications_client import get_authentication_client
from clients.authentications.authentications_schema import LoginRequestSchema
import pytest


@pytest.mark.regression
def test_login_success():
    client = get_authentication_client()
    request = LoginRequestSchema()

    response = client.login_api(request)
    print(response)