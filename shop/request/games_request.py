from pydantic import BaseModel


class GamesRequest(BaseModel):
    name: str = None
    description: str = None
    min_age: int = None
    available: bool = None
    page: int = None