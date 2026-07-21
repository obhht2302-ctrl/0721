"""인메모리 상품 저장 및 조회 서비스."""

from app.schemes.product_scheme import Product, ProductCreate, ProductUpdate


class ProductNotFoundError(LookupError):
    """요청한 상품 ID가 저장소에 없을 때 발생한다."""

    def __init__(self, product_id: int) -> None:
        self.product_id = product_id
        super().__init__(f"상품 ID {product_id}를 찾을 수 없습니다.")


class StockBelowCartQuantityError(ValueError):
    """변경할 재고가 장바구니 수량보다 적을 때 발생한다."""


_products: dict[int, Product] = {}
_next_product_id = 1


def reset_products() -> None:
    """상품 저장소와 ID 발급 상태를 초기화한다."""

    global _next_product_id

    _products.clear()
    _next_product_id = 1


def create_product(payload: ProductCreate) -> Product:
    """상품을 저장하고 발급된 ID를 포함해 반환한다."""

    global _next_product_id

    product = Product(id=_next_product_id, **payload.model_dump())
    _products[product.id] = product
    _next_product_id += 1
    return product


def list_products() -> list[Product]:
    """모든 상품을 ID 오름차순으로 반환한다."""

    return [_products[product_id] for product_id in sorted(_products)]


def search_products(
    keyword: str | None = None,
    category: str | None = None,
) -> list[Product]:
    """상품명과 카테고리 조건에 맞는 상품을 반환한다."""

    normalized_keyword = keyword.casefold() if keyword is not None else None
    normalized_category = category.casefold() if category is not None else None

    return [
        product
        for product in list_products()
        if (
            normalized_keyword is None
            or normalized_keyword in product.name.casefold()
        )
        and (
            normalized_category is None
            or normalized_category == product.category.casefold()
        )
    ]


def get_product(product_id: int) -> Product:
    """ID로 상품 한 건을 조회한다."""

    try:
        return _products[product_id]
    except KeyError as error:
        raise ProductNotFoundError(product_id) from error


def update_product(product_id: int, payload: ProductUpdate) -> Product:
    """입력된 필드만 변경하고 변경된 상품을 반환한다."""

    from app.services import cart_service

    product = get_product(product_id)
    changes = payload.model_dump(exclude_unset=True)
    requested_stock = changes.get("stock")

    if (
        requested_stock is not None
        and requested_stock < cart_service.get_quantity(product_id)
    ):
        raise StockBelowCartQuantityError

    updated = product.model_copy(update=changes)
    _products[product_id] = updated
    return updated


def delete_product(product_id: int) -> Product:
    """ID로 상품을 삭제하고 삭제된 상품을 반환한다."""

    from app.services import cart_service

    try:
        product = _products.pop(product_id)
    except KeyError as error:
        raise ProductNotFoundError(product_id) from error

    cart_service.remove_product(product_id)
    return product
