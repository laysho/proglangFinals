from flask import Flask, request, jsonify
from flask_cors import CORS

# Initialize Flask app
kopeetearia_app = Flask(__name__)

# Allow CORS for the React frontend
CORS(kopeetearia_app, resources={r"/kopeetearia-api/*": {
        "origins": "http://localhost:5173"}})

SERVER_PORT = 8082

# In-memory data store
kopeetearia_orders = []
next_order_id = 1


@kopeetearia_app.route("/kopeetearia-api/add-order", methods=["POST"])
def add_order():
    global next_order_id
    payload = request.get_json()

    name = payload.get("orderName")
    amount = payload.get("price")
    promo = payload.get("isDiscounted", False)

    if not name or amount is None:
        return jsonify({
            "success": False,
            "message": "Both orderName and price are required",
            "data": None
        }), 400

    order_entry = {
        "id": next_order_id,
        "orderName": name,
        "price": amount,
        "isDiscounted": bool(promo)
    }

    kopeetearia_orders.append(order_entry)
    next_order_id += 1

    return jsonify({
        "success": True,
        "message": "Order successfully added",
        "data": order_entry
    }), 201


@kopeetearia_app.route("/kopeetearia-api/orders", methods=["GET"])
def list_orders():
    return jsonify({
        "success": True,
        "message": "Orders fetched",
        "data": kopeetearia_orders
    })


@kopeetearia_app.route("/kopeetearia-api/total-bill", methods=["GET"])
def calculate_bill():
    total_regular = sum(item["price"] for item in kopeetearia_orders)
    total_discounted = sum(
        item["price"] * 0.95 if item["isDiscounted"] else item["price"]
        for item in kopeetearia_orders
    )

    return jsonify({
        "success": True,
        "message": "Bill totals computed",
        "data": {
            "regularBillTotal": total_regular,
            "discountedBillTotal": total_discounted }
    })


@kopeetearia_app.route("/kopeetearia-api/update/<int:order_id>", methods=["PUT"])
def update_order(order_id):
    payload = request.get_json()
    target = next((item for item in kopeetearia_orders if item["id"] == order_id), None)

    if not target:
        return jsonify({
            "success": False,
            "message": "Order not found",
            "data": None}), 404

    target["orderName"] = payload.get("orderName", target["orderName"])
    target["price"] = payload.get("price", target["price"])
    target["isDiscounted"] = payload.get("isDiscounted", target["isDiscounted"])

    return jsonify({
        "success": True,
        "message": "Order updated",
        "data": target})


@kopeetearia_app.route("/kopeetearia-api/delete/<int:order_id>", methods=["DELETE"])
def delete_order(order_id):
    global kopeetearia_orders
    kopeetearia_orders = [item for item in kopeetearia_orders if item["id"] != order_id]

    return jsonify({
        "success": True,
        "message": "Order deleted",
        "data": None
    })


if __name__ == "__main__":
    print(f"Kopeetearia backend running at http://localhost:{SERVER_PORT}")
    kopeetearia_app.run(port=SERVER_PORT, debug=True)
