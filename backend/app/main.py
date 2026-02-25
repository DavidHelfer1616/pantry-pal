from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import recipes, pantry, shopping

# Create all tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Pantry Pal API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(recipes.router)
app.include_router(pantry.router)
app.include_router(shopping.router)


@app.get("/")
def root():
    return {"message": "Pantry Pal API is running"}
