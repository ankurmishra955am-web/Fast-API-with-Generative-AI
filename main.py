from fastapi import FastAPI
from src.routes.ProductRoute import productRoutes


app = FastAPI(
    title="Fast API",
    description="Fast API with Generative AI"
)



@app.get("/home")
def home():
    return {
        "message": " Hi! Welcome visitor."
    }
####  CRUD APIs for PRODUCTS using json file

app.include_router(productRoutes, prefix="/products")







