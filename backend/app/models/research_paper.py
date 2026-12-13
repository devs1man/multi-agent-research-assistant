from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict

class ResearchPaper(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    paper_id: str = Field(min_length=1)
    title: str = Field(min_length=1)
    abstract: str = Field(min_length=1)
    authors: list[str] = Field(default_factory=list)
    published_date: datetime | None = None
    source: str
    year: int | None = None
    url: str | None = None
    doi: str | None = None