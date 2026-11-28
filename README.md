
# Real-Time Fraud Detection Platform

A beginner portfolio project that demonstrates a simple fraud detection API using Python and FastAPI.

## Features

- Accepts transaction details through an API.
- Validates transaction data using Pydantic.
- Checks transactions using basic fraud detection rules.
- Returns whether a transaction is normal or flagged for review.

## Technologies Used

- Python
- FastAPI
- Pydantic
- Uvicorn
- Git and GitHub

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Welcome message |
| POST | `/check-transaction` | Analyze a transaction |

## Example Transaction

Request:

```json
{
  "customer_id": 101,
  "amount": 5000,
  "location": "New York",
  "payment_method": "Credit Card"
}
```

Example response:

```json
{
  "customer_id": 101,
  "transaction_amount": 5000,
  "location": "New York",
  "payment_method": "Credit Card",
  "status": "Flagged for review"
}
```

## Run Locally

Install dependencies:

```bash
python -m pip install fastapi "uvicorn[standard]"
```

Start the API:

```bash
python -m uvicorn api:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

## Current Limitations

This is an educational project. It currently uses simple rule-based fraud detection and is not a production-ready fraud detection system.
