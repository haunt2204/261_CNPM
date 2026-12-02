from flask import render_template, request, redirect, session, jsonify
import dao, utils
from SaleApp import app, login, admin
from flask_login import login_user, logout_user, current_user



@app.route("/")
def index():
    q = request.args.get("q")
    cate_id = request.args.get("cate_id")
    return render_template("index.html", prods=dao.load_products(q=q, cate_id=cate_id))

@app.route("/product/<int:id>")
def details(id):
    return render_template("product-details.html", prod = dao.get_product_by_id(id))

@app.route("/login", methods=['get', 'post'])
def login_my_user():

    if current_user.is_authenticated:
        return redirect("/")

    err_msg = None
    if request.method.__eq__("POST"):
        username = request.form.get("username")
        password = request.form.get("password")

        user = dao.auth_user(username,password)

        if user:
            login_user(user)
            return redirect("/")
        else:
            err_msg = "Tài khoản hoặc mật khẩu không đúng!";

    return render_template("login.html", err_msg=err_msg)

@app.route("/admin-login", methods=["post"])
def admin_login_process():
    err_msg = None
    if request.method.__eq__("POST"):
        username = request.form.get("username")
        password = request.form.get("password")

        user = dao.auth_user(username, password)

        if user:
            login_user(user)
            return redirect("/admin")
        else:
            err_msg = "Tài khoản hoặc mật khẩu không đúng!";

@app.context_processor
def common_attribute():
    return {
        "cates": dao.load_categories(),
        "stats_cart": utils.count_cart(session['cart'])
    }

@login.user_loader
def load_user(user_id):
    return dao.get_user_by_id(user_id)


@app.route("/logout")
def logout_my_user():
    logout_user()
    return redirect("/login")

@app.route("/cart")
def cart():
    # session['cart'] = {
    #     "1": {
    #         "id": "1",
    #         "name": "Iphone 15 PM",
    #         "price": 25000000,
    #         "quantity": 1
    #     },
    #     "3": {
    #         "id": "3",
    #         "name": "Iphone 18 PM",
    #         "price": 45000000,
    #         "quantity": 2
    #     }
    # }
    # print(session.values())
    return render_template("cart.html")

@app.route("/api/carts", methods=["post"])
def add_to_cart():
    cart = session.get('cart')

    if not cart:
        cart = {}

    id = str(request.json.get("id"))

    if id in cart:
        cart[id]['quantity'] += 1
    else:
        cart[id] = {
            "id": id,
            "name": request.json.get("name"),
            "price": request.json.get("price"),
            "quantity": 1
        }

    session['cart'] = cart
    print(session['cart'])
    return jsonify(utils.count_cart(cart))

if __name__=="__main__":
    app.run(debug=True, port=5001)