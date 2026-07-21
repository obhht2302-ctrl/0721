## service_board.py
from app.schemes.schema_board import BoardCreate, BoardGet, BoardUpdate
#from app.core.supabase_client import get_supabase

# 1. 입력
def board_create(board:BoardCreate) -> BoardGet:
    print("Database 에 새로운 게시물이 입력됩니다....")
    print(f"{board.name} {board.description} {board.detail}")
    return BoardGet(
        id="test_id",
        name="test_name",
        description="test_description",
        detail="test_detail",
        created_at="2024-06-01T00:00:00",
        updated_at="2024-06-01T00:00:00"
    )

# 2. 전체조회
def board_get_all() -> list[BoardGet]:
    result = [
        BoardGet(
            id="test_id",
            name="test_name",
            description="test_description",
            detail="test_detail",
            created_at="2024-06-01T00:00:00",
            updated_at="2024-06-01T00:00:00"
        )
    ];
    return result

# 3. 한개조회
def board_get(board_id:int) -> BoardGet:
    print("한개 조회 실행")
    return BoardGet(
            id="test_id",
            name="test_name",
            description="test_description",
            detail="test_detail",
            created_at="2024-06-01T00:00:00",
            updated_at="2024-06-01T00:00:00"
        )

# 4. 삭제
def board_delete(board_id:int) -> BoardGet:
    print("한개 삭제 실행")
    return BoardGet(
            id="test_id",
            name="test_name",
            description="test_description",
            detail="test_detail",
            created_at="2024-06-01T00:00:00",
            updated_at="2024-06-01T00:00:00"
        )

# 5. 수정
def board_update(board:BoardUpdate) -> BoardGet:
    print("Database 에 수정이 처리 됩니다....")
    print(f"{board.name} {board.description} {board.detail}")
    return BoardGet(
            id="test_id",
            name="test_name",
            description="test_description",
            detail="test_detail",
            created_at="2024-06-01T00:00:00",
            updated_at="2024-06-01T00:00:00"
        )