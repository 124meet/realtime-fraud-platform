from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Transaction(BaseModel):
    customer_id: int
    amount: int
    location: str
    payment_method: str


@app.get("/")
def home():
    return {"message": "Welcome to Fraud Detection Platform"}


@app.post("/check-transaction")
def check_transaction(transaction: Transaction):

    if transaction.amount > 3000 or transaction.location != "New York":
        status = "Flagged for review"
    else:
        status = "Normal transaction"

    return {
        "customer_id": transaction.customer_id,
        "transaction_amount": transaction.amount,
        "location": transaction.location,
        "payment_method": transaction.payment_method,
        "status": status
    }