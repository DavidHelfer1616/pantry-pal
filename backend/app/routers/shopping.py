from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import models, schemas
from ..database import get_db

router = APIRouter(prefix="/shopping-list", tags=["shopping"])


@router.post("/", response_model=list[schemas.ShoppingListItem])
def generate_shopping_list(payload: schemas.ShoppingListRequest, db: Session = Depends(get_db)):
    # Aggregate recipe ingredients
    aggregated: dict[str, dict] = {}
    for recipe_id in payload.recipe_ids:
        ingredients = (
            db.query(models.RecipeIngredient)
            .filter(models.RecipeIngredient.recipe_id == recipe_id)
            .all()
        )
        for ing in ingredients:
            key = ing.name.lower()
            if key not in aggregated:
                aggregated[key] = {"name": ing.name, "quantity": 0.0, "unit": ing.unit}
            aggregated[key]["quantity"] += ing.quantity

    # Build pantry lookup
    pantry_items = db.query(models.PantryItem).all()
    pantry = {item.name.lower(): item for item in pantry_items}

    # Compute what's missing
    shopping_list = []
    for key, agg in aggregated.items():
        pantry_item = pantry.get(key)
        have = pantry_item.quantity if pantry_item else 0.0
        needed = agg["quantity"] - have
        if needed > 0:
            shopping_list.append(
                schemas.ShoppingListItem(
                    name=agg["name"],
                    needed=round(needed, 4),
                    unit=agg["unit"],
                    have=have,
                )
            )

    return sorted(shopping_list, key=lambda x: x.name)
