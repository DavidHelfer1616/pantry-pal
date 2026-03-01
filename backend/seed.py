"""Seed script — clears existing data and re-populates with consistent units."""
import sys
import requests

sys.stdout.reconfigure(encoding='utf-8')

BASE = "http://localhost:8000"

# Clear existing data
print("Clearing existing data...")
for recipe in requests.get(f"{BASE}/recipes/").json():
    requests.delete(f"{BASE}/recipes/{recipe['id']}")
for item in requests.get(f"{BASE}/pantry/").json():
    requests.delete(f"{BASE}/pantry/{item['id']}")
print("  Done.\n")

# Pantry — units aligned with recipe ingredient units below
pantry = [
    {"name": "flour",           "quantity": 3,    "unit": "cups"},
    {"name": "eggs",            "quantity": 6,    "unit": "pieces"},
    {"name": "butter",          "quantity": 16,   "unit": "tbsp"},   # 1 cup
    {"name": "milk",            "quantity": 2,    "unit": "cups"},
    {"name": "bananas",         "quantity": 4,    "unit": "pieces"},
    {"name": "salt",            "quantity": 10,   "unit": "tsp"},
    {"name": "olive oil",       "quantity": 1,    "unit": "cups"},
    {"name": "garlic",          "quantity": 10,   "unit": "cloves"},
    {"name": "onion",           "quantity": 3,    "unit": "pieces"},
    {"name": "soy sauce",       "quantity": 8,    "unit": "tbsp"},   # ~0.5 cup
    {"name": "chicken breast",  "quantity": 2,    "unit": "lb"},
    {"name": "broccoli",        "quantity": 1,    "unit": "pieces"},
    {"name": "bell pepper",     "quantity": 2,    "unit": "pieces"},
    {"name": "parmesan",        "quantity": 0.5,  "unit": "cups"},
    {"name": "romaine lettuce", "quantity": 1,    "unit": "pieces"},
    {"name": "baking powder",   "quantity": 4,    "unit": "tsp"},
    {"name": "sugar",           "quantity": 8,    "unit": "tbsp"},   # 0.5 cup
    {"name": "black pepper",    "quantity": 5,    "unit": "tsp"},
]

# Recipes — units match pantry units above so numeric comparison works
recipes = [
    {
        "name": "Banana Pancakes",
        "description": "Fluffy, golden pancakes with mashed banana baked right in.",
        "servings": 2,
        "tags": "breakfast, vegetarian, quick",
        "instructions": (
            "1. Mash 2 ripe bananas in a large bowl.\n"
            "2. Whisk in 2 eggs, 1 cup milk, and 2 tbsp melted butter.\n"
            "3. Stir in 1.5 cups flour, 1 tsp baking powder, 1 tbsp sugar, and a pinch of salt.\n"
            "4. Heat a non-stick pan over medium heat and lightly grease.\n"
            "5. Pour 1/4 cup batter per pancake. Cook until bubbles form (~2 min), flip, cook 1 more min.\n"
            "6. Serve with maple syrup or fresh fruit."
        ),
        "ingredients": [
            {"name": "bananas",       "quantity": 2,    "unit": "pieces"},
            {"name": "eggs",          "quantity": 2,    "unit": "pieces"},
            {"name": "milk",          "quantity": 1,    "unit": "cups"},
            {"name": "butter",        "quantity": 2,    "unit": "tbsp"},
            {"name": "flour",         "quantity": 1.5,  "unit": "cups"},
            {"name": "baking powder", "quantity": 1,    "unit": "tsp"},
            {"name": "sugar",         "quantity": 1,    "unit": "tbsp"},
            {"name": "salt",          "quantity": 0.25, "unit": "tsp"},
        ],
    },
    {
        "name": "Chicken Stir Fry",
        "description": "Quick weeknight stir fry loaded with veggies and savory soy-garlic sauce.",
        "servings": 3,
        "tags": "dinner, chicken, quick, healthy",
        "instructions": (
            "1. Slice chicken breast into thin strips and season with salt and pepper.\n"
            "2. Heat 1 tbsp olive oil in a wok or large skillet over high heat.\n"
            "3. Cook chicken 4-5 min until golden. Remove and set aside.\n"
            "4. Add garlic, broccoli, and bell pepper. Stir fry 3-4 min.\n"
            "5. Return chicken to the pan, pour over soy sauce, toss everything together.\n"
            "6. Serve over rice or noodles."
        ),
        "ingredients": [
            {"name": "chicken breast", "quantity": 1,   "unit": "lb"},
            {"name": "broccoli",       "quantity": 1,   "unit": "pieces"},
            {"name": "bell pepper",    "quantity": 1,   "unit": "pieces"},
            {"name": "garlic",         "quantity": 3,   "unit": "cloves"},
            {"name": "soy sauce",      "quantity": 3,   "unit": "tbsp"},
            {"name": "olive oil",      "quantity": 1,   "unit": "tbsp", "notes": "for the pan"},
            {"name": "salt",           "quantity": 0.5, "unit": "tsp"},
            {"name": "black pepper",   "quantity": 0.5, "unit": "tsp"},
        ],
    },
    {
        "name": "Caesar Salad",
        "description": "Classic Caesar with a homemade dressing and fresh romaine.",
        "servings": 2,
        "tags": "lunch, salad, vegetarian",
        "instructions": (
            "1. Whisk together 1 egg yolk, 2 minced garlic cloves, a squeeze of lemon, and salt.\n"
            "2. Slowly drizzle in olive oil while whisking to emulsify the dressing.\n"
            "3. Stir in black pepper and parmesan.\n"
            "4. Chop romaine lettuce and toss with dressing.\n"
            "5. Top with extra parmesan and croutons if you have them."
        ),
        "ingredients": [
            {"name": "romaine lettuce", "quantity": 1,    "unit": "pieces"},
            {"name": "parmesan",        "quantity": 0.25, "unit": "cups"},
            {"name": "eggs",            "quantity": 1,    "unit": "pieces"},
            {"name": "garlic",          "quantity": 2,    "unit": "cloves"},
            {"name": "olive oil",       "quantity": 0.25, "unit": "cups"},
            {"name": "salt",            "quantity": 0.5,  "unit": "tsp"},
            {"name": "black pepper",    "quantity": 0.25, "unit": "tsp"},
        ],
    },
    {
        "name": "Spaghetti Bolognese",
        "description": "A hearty Italian meat sauce slow-cooked with tomatoes, wine, and aromatics.",
        "servings": 4,
        "tags": "dinner, pasta, italian",
        "instructions": (
            "1. Saute diced onion and garlic in olive oil over medium heat for 5 min.\n"
            "2. Add ground beef, breaking it up, and brown for 8 min.\n"
            "3. Pour in tomato sauce and red wine. Stir well.\n"
            "4. Simmer on low heat for 30 min, stirring occasionally.\n"
            "5. Cook spaghetti according to package instructions.\n"
            "6. Serve sauce over spaghetti, topped with parmesan."
        ),
        "ingredients": [
            {"name": "spaghetti",    "quantity": 400,  "unit": "g"},
            {"name": "ground beef",  "quantity": 500,  "unit": "g"},
            {"name": "onion",        "quantity": 1,    "unit": "pieces"},
            {"name": "garlic",       "quantity": 3,    "unit": "cloves"},
            {"name": "tomato sauce", "quantity": 2,    "unit": "cups"},
            {"name": "olive oil",    "quantity": 2,    "unit": "tbsp"},
            {"name": "parmesan",     "quantity": 0.25, "unit": "cups"},
            {"name": "red wine",     "quantity": 0.5,  "unit": "cups"},
        ],
    },
    {
        "name": "Beef Tacos",
        "description": "Street-style tacos with seasoned beef, fresh salsa, and all the toppings.",
        "servings": 4,
        "tags": "dinner, mexican",
        "instructions": (
            "1. Brown ground beef in a skillet over medium-high heat.\n"
            "2. Season with cumin, chili powder, garlic, salt, and pepper.\n"
            "3. Warm taco shells in the oven at 350F for 5 min.\n"
            "4. Fill shells with beef, shredded cheese, diced tomato, and shredded lettuce.\n"
            "5. Finish with a dollop of sour cream and hot sauce."
        ),
        "ingredients": [
            {"name": "ground beef",  "quantity": 500,  "unit": "g"},
            {"name": "taco shells",  "quantity": 8,    "unit": "pieces"},
            {"name": "cheese",       "quantity": 1,    "unit": "cups"},
            {"name": "tomato",       "quantity": 2,    "unit": "pieces"},
            {"name": "sour cream",   "quantity": 0.5,  "unit": "cups"},
            {"name": "garlic",       "quantity": 2,    "unit": "cloves"},
            {"name": "salt",         "quantity": 0.5,  "unit": "tsp"},
            {"name": "black pepper", "quantity": 0.25, "unit": "tsp"},
        ],
    },
]

print("Seeding pantry...")
for item in pantry:
    r = requests.post(f"{BASE}/pantry/", json=item)
    status = "OK" if r.ok else "FAIL"
    print(f"  [{status}] {item['name']} ({item['quantity']} {item['unit']})")

print("\nSeeding recipes...")
for recipe in recipes:
    r = requests.post(f"{BASE}/recipes/", json=recipe)
    if r.ok:
        data = r.json()
        status = "can make" if data.get("can_make") else "missing items"
        print(f"  [{status}] {recipe['name']}")
    else:
        print(f"  [FAIL] {recipe['name']} -- {r.text}")

print("\nDone! http://localhost:5173")
