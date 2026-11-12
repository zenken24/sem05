from fastapi import FastAPI
from array import array
from fastapi import HTTPException
from pydantic import BaseModel

#products from store yey
products = [
    {"id": 1, "name": "laptop", "price": 75000},
    {"id": 2, "name": "Mouse", "price": 800},
    {"id": 3, "name": "Keyboard", "price": 1500},
    {"id": 4, "name": "Monitor", "price": 18000},
    {"id": 5, "name": "Headphones", "price": 2500},
    {"id": 6, "name": "Webcam", "price": 3500},
    {"id": 7, "name": "Printer", "price": 12000},
    {"id": 8, "name": "USB Drive", "price": 700},
    {"id": 9, "name": "Speakers", "price": 4000},
    {"id": 10, "name": "External Hard Drive", "price": 6500},
]

app = FastAPI()

#playing around w intros
@app.get("/")
def home():
    
    return {"message": "Welcome to Server Programming!"}

#name shows 
@app.get("/hello/{name}")
def get_hello(name: str):

    return {"message": f"Hello, {name}!"}

#age shows 
@app.get("/ageoftheuser/{age}")
def get_age(age: int):
    
    return {"message": f"Your age is {age}!"}

#GET /square/5
# Expected JSON:
#{"number": 5, "square": 25}
@app.get("/square/{number}")
def get_number(number: int):
    sqr = number*number 
    return {"message": f"Square of number is {sqr}!"}

#part C
#task1
@app.get("/getAllProducts")
def get_all_products():
    return products

#task 2 
@app.get("/products/search")
def get_product_by_name(name: str):
    for i in products: 
        if i["name"].lower() == name.lower() : 
            return i
        
    raise HTTPException(status_code=404, detail="Product not found")

#task 3
@app.get("/products/affordable")
def get_product_affordable(price: float):
    affordable_products = []
    for i in products: 
        if i["price"] <= price: 
            affordable_products.append(i)

    return affordable_products


#task2
@app.get("/products/{id}")
def get_product_by_id(id: int):
    for i in products: 
        if i["id"] == id: 
            return i
        
    raise HTTPException(status_code=404, detail="Product not found")

#part D

class ProductCreate(BaseModel):
    id: int
    name: str
    price: float

#task 1
@app.post("/postproduct")
def addnewproduct(product: ProductCreate):
    products.append(product.model_dump())
    return {"Your product is hereeee!!!"}

#task 2 
@app.get("/products/search")
def get_product_by_name(name: str):
    for i in products: 
        if i["name"].lower() == name.lower() : 
            return i
        
    raise HTTPException(status_code=404, detail="Product not found")

#task 3
@app.get("/products/affordable")
def get_product_affordable(price: float):
    affordable_products = []
    for i in products: 
        if i["price"] <= price: 
            affordable_products.append(i)

    return affordable_products