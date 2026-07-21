"""상품 HTTP 엔드포인트."""

from fastapi import APIRouter, Response, status

from app.schemes.common_schema import ApiResponse
from app.schemes.product_scheme import Product, ProductCreate, ProductUpdate
from app.services import product_service

router = APIRouter(prefix="/products", tags=["products"])


@router.post(
    "",
    response_model=ApiResponse[Product],
    status_code=status.HTTP_201_CREATED,
)
def create_product(payload: ProductCreate) -> ApiResponse[Product]:
    product = product_service.create_product(payload)
    return ApiResponse(
        success=True,
        message="상품을 등록했습니다.",
        data=product,
    )


@router.get("", response_model=ApiResponse[list[Product]])
def list_products() -> ApiResponse[list[Product]]:
    return ApiResponse(
        success=True,
        message="상품 목록을 조회했습니다.",
        data=product_service.list_products(),
    )


@router.get("/search", response_model=ApiResponse[list[Product]])
def search_products(
    keyword: str | None = None,
    category: str | None = None,
) -> ApiResponse[list[Product]]:
    return ApiResponse(
        success=True,
        message="상품 검색을 완료했습니다.",
        data=product_service.search_products(
            keyword=keyword,
            category=category,
        ),
    )


def _not_found_response(response: Response) -> ApiResponse[Product]:
    response.status_code = status.HTTP_404_NOT_FOUND
    return ApiResponse(
        success=False,
        message="상품을 찾을 수 없습니다.",
        data=None,
    )


@router.get("/{product_id}", response_model=ApiResponse[Product])
def get_product(
    product_id: int,
    response: Response,
) -> ApiResponse[Product]:
    try:
        product = product_service.get_product(product_id)
    except product_service.ProductNotFoundError:
        return _not_found_response(response)

    return ApiResponse(
        success=True,
        message="상품을 조회했습니다.",
        data=product,
    )


@router.patch("/{product_id}", response_model=ApiResponse[Product])
def update_product(
    product_id: int,
    payload: ProductUpdate,
    response: Response,
) -> ApiResponse[Product]:
    try:
        product = product_service.update_product(product_id, payload)
    except product_service.ProductNotFoundError:
        return _not_found_response(response)
    except product_service.StockBelowCartQuantityError:
        response.status_code = status.HTTP_400_BAD_REQUEST
        return ApiResponse(
            success=False,
            message="장바구니 수량보다 재고를 낮출 수 없습니다.",
            data=None,
        )

    return ApiResponse(
        success=True,
        message="상품을 수정했습니다.",
        data=product,
    )


@router.delete("/{product_id}", response_model=ApiResponse[Product])
def delete_product(
    product_id: int,
    response: Response,
) -> ApiResponse[Product]:
    try:
        product = product_service.delete_product(product_id)
    except product_service.ProductNotFoundError:
        return _not_found_response(response)

    return ApiResponse(
        success=True,
        message="상품을 삭제했습니다.",
        data=product,
    )
