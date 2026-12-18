
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class AssetCreateSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")

    portfolio_id: int = Field(gt=0)

    asset_name: str = Field(
        min_length=1,
        max_length=100,
    )

    asset_type: str = Field(
        min_length=1,
        max_length=50,
    )

    city: str = Field(
        min_length=1,
        max_length=100,
    )

    asset_value: Decimal = Field(ge=0)


class AssetUpdateSchema(AssetCreateSchema):
    pass
