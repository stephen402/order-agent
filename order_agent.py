from fastapi import FastAPI
from datetime import datetime

app = FastAPI()

# Store orders in memory
orders = []

# Agent Identity
agent_identity = {
    "agent_name": "OrderAgent",
    "version": "1.0",
    "description": "Processes orders and notifies owner",
    "capabilities": [
        "receive_orders",
        "notify_owner",
        "log_transactions"
    ],
    "status": "active",
    "developer": "Stephen",
    "location": "India"
}

# Home route
@app.get("/")
def home():
    return {"message": "Order Agent Running"}

# Create new order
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

# Get all orders
@app.get("/orders")
def get_orders():
    return orders

# Agent identity route
@app.get("/identity")
def identity():
    return agent_identity
