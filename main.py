from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

users ={
       "mohsin":{"pin":1234, "balance" :5000},
       "ali":{"pin":1222, "balance" :50000},
       "sk":{"pin":3333, "balance" :100000}
}

class AuthRequest(BaseModel):
    name: str
    pin_number: int

@app.get("/")
async def root():
    return {"message": "Bank API running"}

@app.post("/authenticate")
async def authenticate(auth_request: AuthRequest):
    user = users.get(auth_request.name)
    if not user or user["pin"] != auth_request.pin_number:
        return {"error": "Invalid Credentials"}
    return {"name": auth_request.name, "bank_balance": user["balance"]}

class DepositRequest(BaseModel):
    name: str
    amount: float

@app.post("/deposit")
async def deposit(deposit_request: DepositRequest):
    user = users.get(deposit_request.name)
    if not user:
        return {"error": "User not found"}
    user["balance"] += deposit_request.amount
    return {"name": deposit_request.name, "bank_balance": user["balance"]}

class TransferRequest(BaseModel):
    sender_name: str
    sender_pin: int
    recipient_name: str
    amount: float

@app.post("/bank-transfer")
async def bank_transfer(transfer_request: TransferRequest):
    sender = users.get(transfer_request.sender_name)
    recipient = users.get(transfer_request.recipient_name)

    # Authenticate sender
    if not sender or sender["pin"] != transfer_request.sender_pin:
        return {"error": "Invalid Sender Credentials"}

    # Check if recipient exists
    if not recipient:
        return {"error": "Recipient not found"}

    # Check for sufficient balance
    if sender["balance"] < transfer_request.amount:
        return {"error": "Insufficient balance"}

    # Perform transaction
    sender["balance"] -= transfer_request.amount
    recipient["balance"] += transfer_request.amount

    return {
        "message": "Transfer successful",
        "sender": {
            "name": transfer_request.sender_name,
            "updated_balance": sender["balance"]
        },
        "recipient": {
            "name": transfer_request.recipient_name,
            "updated_balance": recipient["balance"]
        }
    }



