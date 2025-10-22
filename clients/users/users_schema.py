from pydantic import BaseModel, EmailStr, Field, ConfigDict
from tools.fakers import fake

class CreateUserRequestSchema(BaseModel):
    """
    Модель запроса на создание пользователя
    """

    model_config = ConfigDict(populate_by_name=True)

    email: str = Field(default_factory=fake.email)
    password: str = Field(default_factory=fake.password)
    last_name: str = Field(alias="lastName", default_factory=fake.last_name)
    first_name: str = Field(alias="firstName", default_factory=fake.first_name)
    middle_name: str = Field(alias="middleName", default_factory=fake.middle_name)


class CreateUserResponseSchema(BaseModel):
    """
    Модель ответа на запрос по созданию пользователя
    """

    id: str
    email: EmailStr
    last_name: str = Field(alias="lastName")
    first_name: str = Field(alias="firstName")
    middle_name: str = Field(alias="middleName")


class UserSchema(BaseModel):
    """
    Модель созданного пользователя
    """
    model_config = ConfigDict(populate_by_name=True)

    id: str
    email: EmailStr
    last_name: str = Field(alias="lastName")
    first_name: str = Field(alias="firstName")
    middle_name: str = Field(alias="middleName")


class UpdateUserRequestSchema(BaseModel):
    """
    Модель запроса на обновления пользователя (PATCH)
    """
    model_config = ConfigDict(populate_by_name=True)

    email: str | None = Field(default_factory=fake.email)
    last_name: str | None = Field(alias="lastName", default_factory=fake.last_name)
    first_name: str | None = Field(alias="firstName", default_factory=fake.first_name)
    middle_name: str | None = Field(alias="middleName", default_factory=fake.middle_name)


class UpdateUserResponseSchema(BaseModel):
    """
    Модель ответа на запрос обновления пользователя
    """
    user: UserSchema

class GetUserResponseSchema(BaseModel):
    """
    Модель пользователя, на запрос получения пользователя
    """
    user: UserSchema
