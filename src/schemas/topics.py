from typing import Optional

from pydantic import BaseModel, ConfigDict

from src.models.topics import Themes



class TopicsSchema(BaseModel):
    id: int
    name: str
    theme: Themes
    description: Optional[str] = None


class TopicsAdd(BaseModel):
    name: str
    theme: Themes
    description: Optional[str] = None

class TopicsPatch(BaseModel):
    name: Optional[str] = None
    theme: Optional[Themes] = None
    description: Optional[str] = None