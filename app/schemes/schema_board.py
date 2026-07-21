# 게시판 스키마

# schema_board.py
from pydantic import BaseModel

class BoardCreate(BaseModel):
    name:str
    description:str
    detail:str

class BoardUpdate(BaseModel):
    id:str
    name:str
    description:str
    detail:str
    updated_at:str

class BoardGet(BaseModel):
    id:str
    name:str
    description:str
    detail:str
    created_at:str
    updated_at:str
