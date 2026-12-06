#so i am creating a graph now
#first thing i create is graph

import os

#1)types DICT
from typing import TypedDict 
class State(TypedDict):
    topic: str
    summary: str
    score: str
#2)pydantic approach
#it is good at data validation and type checking at runtime
from pydantic import BaseModel, field_validator

class StateModel(BaseModel):
    topic: str
    summary: str
    score: str

    @field_validator('score')
    def validate_score(cls, value):
        if not value < 0:
            raise ValueError('Score must be positive')
        return value

#python dataclasses approach
#standard python dataclass but used very rarely
from dataclasses import dataclass, field

@dataclass
class State:
    topic: str = " "
    summary: str = " "
    score: list = field(default=list)

#4) Using LangGraph
from langgraph.graph import MeassageState
class State(MeassageState):
    topic: str
    summary: str
    score: str