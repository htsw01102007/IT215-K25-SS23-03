from pydantic import BaseModel


class ResourceCreate(BaseModel):
    title: str
    description: str
    url: str
    is_published: bool = False


class ResourceResponse(BaseModel):
    id: int
    title: str
    description: str
    url: str
    is_published: bool
    created_by: str