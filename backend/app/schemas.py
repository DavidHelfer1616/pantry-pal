from datetime import datetime
from typing import Optional
from pydantic import BaseModel


# ── Recipe Ingredient ──────────────────────────────────────────────────────────

class IngredientBase(BaseModel):
    name: str
    quantity: float
    unit: str = ""
    notes: str = ""


class IngredientCreate(IngredientBase):
    pass


class Ingredient(IngredientBase):
    id: int
    recipe_id: int

    class Config:
        from_attributes = True


class IngredientWithPantry(Ingredient):
    pantry_quantity: float = 0.0
    pantry_unit: str = ""
    have_enough: bool = False


# ── Recipe ─────────────────────────────────────────────────────────────────────

class RecipeBase(BaseModel):
    name: str
    description: str = ""
    instructions: str = ""
    servings: int = 1
    tags: str = ""


class RecipeCreate(RecipeBase):
    ingredients: list[IngredientCreate] = []


class RecipeUpdate(RecipeBase):
    ingredients: list[IngredientCreate] = []


class RecipeSummary(RecipeBase):
    id: int
    created_at: datetime
    can_make: bool = False

    class Config:
        from_attributes = True


class RecipeDetail(RecipeSummary):
    ingredients: list[IngredientWithPantry] = []


# ── Pantry ─────────────────────────────────────────────────────────────────────

class PantryItemBase(BaseModel):
    name: str
    quantity: float
    unit: str = ""


class PantryItemCreate(PantryItemBase):
    pass


class PantryItemUpdate(BaseModel):
    quantity: float
    unit: str = ""


class PantryItem(PantryItemBase):
    id: int
    updated_at: datetime

    class Config:
        from_attributes = True


# ── Shopping List ──────────────────────────────────────────────────────────────

class ShoppingListRequest(BaseModel):
    recipe_ids: list[int]


class ShoppingListItem(BaseModel):
    name: str
    needed: float
    unit: str
    have: float
