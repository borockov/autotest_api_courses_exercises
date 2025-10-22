from pydantic import BaseModel, Field, ConfigDict, HttpUrl, FilePath
from tools.fakers import fake

class CreateFileRequestSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    filename: str = Field(default_factory=lambda: f"{fake.uuid4}.png")
    directory: str = Field(default="tests")
    upload_file: FilePath


class FileSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: str
    filename: str
    directory: str
    url: HttpUrl


class CreateFileResponseSchema(BaseModel):
    file: FileSchema


class GetfileResponseSchema(BaseModel):
    file: FileSchema
