# Order Processing Agent

This project demonstrates an autonomous agent that processes orders, performs actions, and logs events.

It showcases how agents can act in real-world workflows by receiving requests, triggering actions, and maintaining state.

This aligns with the vision of action-oriented agent infrastructure.

## What the Agent Does

• Receives new orders via API  
• Confirms processing  
• Notifies the owner  
• Logs transactions with timestamp  
• Maintains runtime order history  

## Why This Matters

This project demonstrates how action-oriented agents can automate real-world business workflows.

Such agents can serve as building blocks for systems where software entities identify themselves, act, and collaborate.

## API Endpoints

### ➤ Create Order
POST `/new_order`

### ➤ View Orders
GET `/orders`

### ➤ Agent Status
GET `/`

## How to Run

Install dependencies:

pip install fastapi uvicorn

Start the agent:

python -m uvicorn order_agent:app --reload

Open in browser:

http://127.0.0.1:8000/docs

## Future Improvements

• Agent identity & capability registry  
• Agent-to-agent communication  
• Payment integration  
• Cloud deployment  
• Database storage  



