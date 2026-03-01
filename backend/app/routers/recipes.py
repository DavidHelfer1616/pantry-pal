from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas
from ..database import get_db
from ..units import have_enough

router = APIRouter(prefix="/recipes", tags=["recipes"])


def _pantry_map(db: Session) -> dict[str, models.PantryItem]:
    items = db.query(models.PantryItem).all()
    return {item.name.lower(): item for item in items}


def _can_make(recipe: models.Recipe, pantry: dict) -> bool:
    for ing in recipe.ingredients:
        pantry_item = pantry.get(ing.name.lower())
        if pantry_item is None:
            return False
        if not have_enough(pantry_item.quantity, pantry_item.unit, ing.quantity, ing.unit):
            return False
    return True


@router.get("/", response_model=list[schemas.RecipeSummary])
def list_recipes(db: Session = Depends(get_db)):
    recipes = db.query(models.Recipe).order_by(models.Recipe.created_at.desc()).all()
    pantry = _pantry_map(db)
    result = []
    for r in recipes:
        summary = schemas.RecipeSummary.model_validate(r)
        summary.can_make = _can_make(r, pantry)
        result.append(summary)
    return result


@router.post("/", response_model=schemas.RecipeDetail, status_code=201)
def create_recipe(payload: schemas.RecipeCreate, db: Session = Depends(get_db)):
    recipe = models.Recipe(
        name=payload.name,
        description=payload.description,
        instructions=payload.instructions,
        servings=payload.servings,
        tags=payload.tags,
    )
    db.add(recipe)
    db.flush()

    for ing in payload.ingredients:
        db.add(models.RecipeIngredient(recipe_id=recipe.id, **ing.model_dump()))

    db.commit()
    db.refresh(recipe)
    return _detail_with_pantry(recipe, db)


@router.get("/{recipe_id}", response_model=schemas.RecipeDetail)
def get_recipe(recipe_id: int, db: Session = Depends(get_db)):
    recipe = db.query(models.Recipe).filter(models.Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return _detail_with_pantry(recipe, db)


@router.put("/{recipe_id}", response_model=schemas.RecipeDetail)
def update_recipe(recipe_id: int, payload: schemas.RecipeUpdate, db: Session = Depends(get_db)):
    recipe = db.query(models.Recipe).filter(models.Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")

    recipe.name = payload.name
    recipe.description = payload.description
    recipe.instructions = payload.instructions
    recipe.servings = payload.servings
    recipe.tags = payload.tags

    # Replace ingredients
    db.query(models.RecipeIngredient).filter(
        models.RecipeIngredient.recipe_id == recipe_id
    ).delete()
    for ing in payload.ingredients:
        db.add(models.RecipeIngredient(recipe_id=recipe.id, **ing.model_dump()))

    db.commit()
    db.refresh(recipe)
    return _detail_with_pantry(recipe, db)


@router.delete("/{recipe_id}", status_code=204)
def delete_recipe(recipe_id: int, db: Session = Depends(get_db)):
    recipe = db.query(models.Recipe).filter(models.Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    db.delete(recipe)
    db.commit()


def _detail_with_pantry(recipe: models.Recipe, db: Session) -> schemas.RecipeDetail:
    pantry = _pantry_map(db)
    detail = schemas.RecipeDetail.model_validate(recipe)
    detail.can_make = _can_make(recipe, pantry)
    enriched = []
    for ing in recipe.ingredients:
        item = schemas.IngredientWithPantry.model_validate(ing)
        pantry_item = pantry.get(ing.name.lower())
        if pantry_item:
            item.pantry_quantity = pantry_item.quantity
            item.pantry_unit = pantry_item.unit
            item.have_enough = have_enough(pantry_item.quantity, pantry_item.unit, ing.quantity, ing.unit)
        enriched.append(item)
    detail.ingredients = enriched
    return detail
