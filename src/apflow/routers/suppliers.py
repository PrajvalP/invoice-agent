from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from apflow.db import get_db
from apflow.models import Supplier
from apflow.schemas import SupplierCreate, SupplierRead, SupplierUpdate

# All routes here start with /suppliers and are grouped under "suppliers" in /docs
router = APIRouter(prefix="/suppliers", tags=["suppliers"])


@router.post("", response_model=SupplierRead, status_code=status.HTTP_201_CREATED)
def create_supplier(payload: SupplierCreate, db: Session = Depends(get_db)):
    supplier = Supplier(**payload.model_dump())
    db.add(supplier)
    db.commit()
    return supplier


@router.get("", response_model=list[SupplierRead])
def list_suppliers(
    limit: int = Query(50, ge=1, le=200),  # page size, capped so nobody can fetch everything at once
    offset: int = Query(0, ge=0),  # how many to skip
    db: Session = Depends(get_db),
):
    stmt = select(Supplier).order_by(Supplier.id).limit(limit).offset(offset)
    return db.scalars(stmt).all()


@router.get("/{supplier_id}", response_model=SupplierRead)
def get_supplier(supplier_id: int, db: Session = Depends(get_db)):
    supplier = db.get(Supplier, supplier_id)
    if supplier is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, f"Supplier {supplier_id} not found")
    return supplier

@router.patch("/{supplier_id}", response_model=SupplierRead)
def update_supplier(supplier_id: int, payload: SupplierUpdate, db: Session = Depends(get_db)):
    supplier = db.get(Supplier, supplier_id)
    if supplier is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, f"Supplier {supplier_id} not found")
    # exclude_unset: only fields the client actually sent, so others aren't wiped to None
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(supplier, field, value)
    db.commit()
    return supplier


@router.delete("/{supplier_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_supplier(supplier_id: int, db: Session = Depends(get_db)):
    supplier = db.get(Supplier, supplier_id)
    if supplier is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, f"Supplier {supplier_id} not found")
    db.delete(supplier)
    db.commit()