# Order Processing Agent

This agent receives orders, confirms them, notifies the owner, and logs transactions.

## Why this matters
Demonstrates autonomous agent actions in business workflows.

## Features
- Receive order
- Confirm processing
- Notify owner
- Maintain order log

## How to run

pip install fastapi uvicorn
python -m uvicorn order_agent:app --reload

Open:
http://127.0.0.1:8000/docs

## Future Improvements
- Payment integration
- Multi-agent communication
- Cloud deployment
