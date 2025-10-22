from pydantic import BaseModel, EmailStr, Field, ConfigDict
from tools.fakers import fake

class LoginRequestSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    email: str = Field(default_factory=fake.email)
    password: str = Field(default_factory=fake.password)


class TokenSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    token_type: str = Field(alias="tokenType")
    access_token: str = Field(alias="accessToken")
    refresh_token: str = Field(alias="refreshToken")


class LoginResponseSchema(BaseModel):
    token: TokenSchema


class RefreshTokenRequestSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    refresh_token: str = Field(alias="refreshToken", default_factory=fake.sentence)
