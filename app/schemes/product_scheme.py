
"""상품 요청 및 응답 스키마."""

from typing import Annotated

from pydantic import BaseModel, Field, StringConstraints, model_validator

NonBlankText = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=1),
]


class ProductCreate(BaseModel):
    """상품 생성에 필요한 필드."""

    category: NonBlankText
    name: NonBlankText
    price: int = Field(ge=1)
    stock: int = Field(ge=0)

class Product(BaseModel):
    id: int = Field(ge=1)
    category: str = Field(min_length=1, examples=["전자제품"])
    name: str = Field(min_length=1, examples=["무선 키보드"])
    price: int = Field(ge=0, examples=[30000])
    stock: int = Field(ge=0, examples=[10])

class ProductUpdate(BaseModel):
    """기존 상품에서 변경할 수 있는 필드."""

    category: NonBlankText | None = None
    name: NonBlankText | None = None
    price: int | None = Field(default=None, ge=1)
    stock: int | None = Field(default=None, ge=0)

    @model_validator(mode="after")
    def require_at_least_one_field(self) -> "ProductUpdate":
        if not self.model_fields_set:
            raise ValueError("수정할 필드를 하나 이상 입력해야 합니다.")
        if any(getattr(self, field_name) is None for field_name in self.model_fields_set):
            raise ValueError("입력한 수정 필드는 null일 수 없습니다.")
        return self
