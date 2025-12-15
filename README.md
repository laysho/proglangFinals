# KopeeTearia Flask Backend

Final Exam – Backend Server Implementation (PROGLANG38562)

## Requirements
- Python 3.10+
- pip

## Setup
```bash
pip install -r requirements.txt
python app.py

## Tests
Add a new order (POST) http://localhost:8082/kopeetearia-api/add-order Body (JSON example):

{
  "orderName": "Café Latte",
  "price": 5.50,
  "discounted": true
}
Get all orders (GET) http://localhost:8082/kopeetearia-api/orders (no body required)
Get total bill (GET) http://localhost:8082/kopeetearia-api/total-bill (no body required)

Update an order by ID (PUT) http://localhost:8082/kopeetearia-api/update/1 Body (JSON example):
{
  "orderName": "Café Latte (Large)",
  "price": 6.25,
  "discounted": true
}
Delete an order by ID (DELETE) http://localhost:8082/kopeetearia-api/delete/1 (no body required)

