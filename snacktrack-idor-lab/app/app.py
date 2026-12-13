"""SnackTrack: a fictional food delivery app that is VULNERABLE ON PURPOSE.
For local learning only. Never deploy it to a public server.
"""
import base64
import hashlib
import os
import secrets

from flask import Flask, abort, jsonify, redirect, render_template, request, session

from data import ORDERS, USERS

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)
FIXED = os.getenv("FIXED") == "1"


def unseal(blob):
    # Only here so the flag is not readable with a quick grep. Not real crypto.
    key = hashlib.sha256(b"snacktrack-lab").digest()
    return bytes(b ^ key[i % 32] for i, b in enumerate(base64.b64decode(blob))).decode()


def current_user():
    uid = session.get("uid")
    if uid is None:
        abort(401)
    return USERS[uid]


@app.route("/", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        for uid, user in USERS.items():
            if (user.get("password") and user["username"] == request.form.get("username")
                    and user["password"] == request.form.get("password")):
                session["uid"] = uid
                return redirect("/dashboard")
        error = "Wrong username or password"
    return render_template("login.html", error=error)


@app.route("/dashboard")
def dashboard():
    if "uid" not in session:
        return redirect("/")
    return render_template("dashboard.html", name=current_user()["name"])


@app.route("/orders/<int:order_id>")
def order_page(order_id):
    # Page shell only; the data comes from /api/orders/<id>.
    if "uid" not in session:
        return redirect("/")
    return render_template("order.html", name=current_user()["name"], order_id=order_id)


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


@app.route("/api/me/orders")
def my_orders():
    current_user()
    return jsonify([{"id": oid, "item": o["item"]}
                    for oid, o in ORDERS.items() if o["user_id"] == session["uid"]])


@app.route("/api/orders/<int:order_id>")
def get_order(order_id):
    current_user()  # authentication: are you logged in?
    order = ORDERS.get(order_id)
    if order is None:
        abort(404)
    # BUG (unless FIXED): nobody asks whether this order is YOURS.
    if FIXED and order["user_id"] != session["uid"]:
        abort(404)
    owner = USERS[order["user_id"]]
    return jsonify({"id": order_id, **order, "status": "Delivered",
                    "customer": owner["name"], "address": owner["address"],
                    "phone": owner["phone"]})


@app.route("/api/users/<int:user_id>")
def get_user(user_id):
    current_user()
    user = USERS.get(user_id)
    if user is None:
        abort(404)
    # Same bug, different object.
    if FIXED and user_id != session["uid"]:
        abort(404)
    profile = {k: v for k, v in user.items() if k not in ("password", "sealed_note")}
    if "sealed_note" in user:
        profile["private_note"] = unseal(user["sealed_note"])
    return jsonify({"id": user_id, **profile})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
