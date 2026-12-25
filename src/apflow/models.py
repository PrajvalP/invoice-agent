from datetime import datetime

from sqlalchemy import DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column

from apflow.db import Base


class Supplier(Base):
    __tablename__ = "suppliers"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(200))
    vat_number: Mapped[str] = mapped_column(String(20), unique=True)  # one supplier per VAT number
    email: Mapped[str | None] = mapped_column(String(254))
    bank_account: Mapped[str | None] = mapped_column(String(34))  # IBAN max length
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()  # DB sets the time on insert
    )