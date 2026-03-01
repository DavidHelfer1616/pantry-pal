# Unit conversion utilities for pantry quantity comparisons.
# Converts quantities to a common base unit within each category so that
# e.g. 1 kg is correctly recognised as more than 500 g.

# Base units: grams (weight), millilitres (volume).
# Counts (pieces, cloves, …) have no cross-unit conversion.

_WEIGHT_TO_G: dict[str, float] = {
    "g": 1,
    "gram": 1,
    "grams": 1,
    "kg": 1000,
    "kilogram": 1000,
    "kilograms": 1000,
    "lb": 453.592,
    "lbs": 453.592,
    "pound": 453.592,
    "pounds": 453.592,
    "oz": 28.3495,
    "ounce": 28.3495,
    "ounces": 28.3495,
}

_VOLUME_TO_ML: dict[str, float] = {
    "ml": 1,
    "milliliter": 1,
    "milliliters": 1,
    "millilitre": 1,
    "millilitres": 1,
    "l": 1000,
    "liter": 1000,
    "liters": 1000,
    "litre": 1000,
    "litres": 1000,
    "tsp": 4.92892,
    "teaspoon": 4.92892,
    "teaspoons": 4.92892,
    "tbsp": 14.7868,
    "tablespoon": 14.7868,
    "tablespoons": 14.7868,
    "cup": 236.588,
    "cups": 236.588,
    "fl oz": 29.5735,
    "fluid oz": 29.5735,
    "fluid ounce": 29.5735,
    "fluid ounces": 29.5735,
}


def _normalise(quantity: float, unit: str) -> tuple[float, str] | None:
    """Return (quantity_in_base, category) or None if unit is unrecognised."""
    u = unit.strip().lower()
    if u in _WEIGHT_TO_G:
        return quantity * _WEIGHT_TO_G[u], "weight"
    if u in _VOLUME_TO_ML:
        return quantity * _VOLUME_TO_ML[u], "volume"
    return None


def convert(quantity: float, from_unit: str, to_unit: str) -> float | None:
    """Convert quantity from one unit to another. Returns None if incompatible."""
    if from_unit.strip().lower() == to_unit.strip().lower():
        return quantity
    f = _normalise(quantity, from_unit)
    t = _normalise(1, to_unit)
    if f is None or t is None or f[1] != t[1]:
        return None
    return f[0] / t[0]


def have_enough(pantry_qty: float, pantry_unit: str,
                needed_qty: float, needed_unit: str) -> bool:
    """Return True if pantry_qty pantry_unit >= needed_qty needed_unit."""
    p = _normalise(pantry_qty, pantry_unit)
    n = _normalise(needed_qty, needed_unit)

    # Both units recognised and in the same category → compare in base units.
    if p is not None and n is not None and p[1] == n[1]:
        return p[0] >= n[0]

    # Same unit string (or both unrecognised) → compare raw numbers.
    if pantry_unit.strip().lower() == needed_unit.strip().lower():
        return pantry_qty >= needed_qty

    # Different incompatible units → assume we don't have enough.
    return False
