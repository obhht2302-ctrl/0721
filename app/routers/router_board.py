# 게시판 (board) 관련 API 라우터

from fastapi import APIRouter, Depends
from app.schemes.schema_board import *
from app.services.service_board import *

router_board = APIRouter()

# 1. create
@router_board.post("/board/create")
def create(board:BoardCreate) -> BoardGet:
    """  """
    return board_create(board)

# 2. 한개 조회
@router_board.get("/board/get/{board_id}")
def get(board_id:int) -> BoardGet:
    return board_get(board_id)

# 3. 전체 조회
@router_board.get("/board/getall")
def get_all() -> list[BoardGet]:
    return board_get_all()

# 4. 한개 삭제
@router_board.delete("/board/delete/{board_id}")
def delete(board_id:int) -> BoardGet:
    return board_delete(board_id)

# 5. 수정
@router_board.put("/board/put")
def put(board:BoardUpdate) -> BoardGet:
    """  """
    return board_update(board)