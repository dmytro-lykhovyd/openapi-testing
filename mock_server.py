from flask import Flask, jsonify, request
from faker import Faker
faker = Faker()

app = Flask(__name__)

# Проста база користувачів для прикладу
users = {
    1: {
        "id": 1,
        "name": faker.name(),
        "phone": faker.phone_number(),
    },
    2: {
        "id": 2,
        "name": faker.name(),
        "phone": faker.phone_number(),
    }
}


@app.route("/users/<int:user_id>", methods=["GET"])
def get_users_list(user_id):
    pass


@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    prefer_status = request.headers.get("Prefer")

    # Можливість форсувати статус код, як у твоєму прикладі з curl
    if prefer_status and "statusCode=" in prefer_status:
        code = int(prefer_status.split("=")[1])
        return jsonify({"error": f"Forced status {code}"}), code

    # Якщо користувача немає — 404
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    return jsonify(users[user_id])


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=4010, debug=True)
