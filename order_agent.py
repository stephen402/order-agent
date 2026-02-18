from fastapi import FastAPI
from datetime import datetime

app = FastAPI()

orders = []

@app.get("/")
def home():
    return {"message": "Order Agent Running"}

@app.post("/new_order")
def new_order(item: str, amount: int):
    order = {
        "item": item,
        "amount": amount,
        "time": str(datetime.now()),
        "status": "Owner Notified"
    }

    orders.append(order)

    return {
        "message": "Order received & owner notified",
        "order": order
    }

@app.get("/orders")
def get_orders():
    return orders
