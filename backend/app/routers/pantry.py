from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas
from ..database import get_db

router = APIRouter(prefix="/pantry", tags=["pantry"])


@router.get("/", response_model=list[schemas.PantryItem])
def list_pantry(db: Session = Depends(get_db)):
    return db.query(models.PantryItem).order_by(models.PantryItem.name).all()


@router.post("/", response_model=schemas.PantryItem, status_code=201)
def upsert_pantry_item(payload: schemas.PantryItemCreate, db: Session = Depends(get_db)):
    existing = (
        db.query(models.PantryItem)
        .filter(models.PantryItem.name.ilike(payload.name))
        .first()
    )
    if existing:
        existing.quantity = payload.quantity
        existing.unit = payload.unit
        existing.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(existing)
        return existing

    item = models.PantryItem(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.put("/{item_id}", response_model=schemas.PantryItem)
def update_pantry_item(item_id: int, payload: schemas.PantryItemUpdate, db: Session = Depends(get_db)):
    item = db.query(models.PantryItem).filter(models.PantryItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Pantry item not found")
    item.quantity = payload.quantity
    item.unit = payload.unit
    item.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(item)
    return item


@router.delete("/{item_id}", status_code=204)
def delete_pantry_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.PantryItem).filter(models.PantryItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Pantry item not found")
    db.delete(item)
    db.commit()
