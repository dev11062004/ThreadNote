from typing import Annotated
from pydantic import BaseModel, ConfigDict, Field, StringConstraints

Title = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=160)]
Tag = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=64)]


class Input(BaseModel):
    model_config = ConfigDict(extra="forbid")


class NewNote(Input):
    title: Title
    content: str = Field(default="", max_length=100000)
    tags: list[Tag] = Field(default_factory=list, max_length=40)


class NewLink(Input):
    target_id: int = Field(gt=0)


class NoteRef(BaseModel):
    id: int
    title: str


class Note(NoteRef):
    tags: list[str]
    created_at: str


class Detail(Note):
    content: str
    linked_notes: list[NoteRef]
    backlinks: list[NoteRef]
    unresolved_titles: list[str]


class Edge(BaseModel):
    source: int
    target: int


class Graph(BaseModel):
    nodes: list[NoteRef]
    edges: list[Edge]
