from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field


# What a client sends to create a supplier
class SupplierCreate(BaseModel):
    name: Annotated[str, Field(min_length=1, max_length=200)]
    vat_number: Annotated[str, Field(pattern=r"^[A-Z]{2}[A-Z0-9]{2,18}$")]  # e.g. SE556012345601
    email: str | None = None
    bank_account: Annotated[str | None, Field(max_length=34)] = None


# What the API sends back
class SupplierRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)  # build from a SQLAlchemy object

    id: int
    name: str
    vat_number: str
    email: str | None
    bank_account: str | None
    created_at: datetime

# What a client may change; every field optional, VAT number not changeable
class SupplierUpdate(BaseModel):
    name: Annotated[str | None, Field(min_length=1, max_length=200)] = None
    email: str | None = None
    bank_account: Annotated[str | None, Field(max_length=34)] = None