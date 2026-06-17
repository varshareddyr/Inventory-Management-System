from flask import Flask, render_template, request, redirect, flash
import sqlite3

app = Flask(__name__)

app.secret_key = "inventory-secret-key"

DATABASE = "inventory.db"


def get_db():

    conn = sqlite3.connect(DATABASE)
    return conn



def init_db():

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products(

        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        stock INTEGER NOT NULL

    )
    """)

    conn.commit()
    conn.close()



@app.route("/")
def home():

    search = request.args.get("search")


    conn = get_db()
    cursor = conn.cursor()


    if search:

        cursor.execute(
            "SELECT * FROM products WHERE name LIKE ?",
            ('%' + search + '%',)
        )

    else:

        cursor.execute(
            "SELECT * FROM products"
        )


    products = cursor.fetchall()

    conn.close()


    return render_template(
        "index.html",
        products=products
    )




@app.route("/add", methods=["POST"])
def add_product():

    name = request.form["name"]

    stock = int(request.form["stock"])


    conn = get_db()

    cursor = conn.cursor()


    cursor.execute(
        "INSERT INTO products(name,stock) VALUES (?,?)",
        (name,stock)
    )


    conn.commit()

    conn.close()


    flash(
        "Product added successfully!",
        "success"
    )


    return redirect("/")





@app.route("/update/<int:id>", methods=["POST"])
def update_stock(id):

    amount = int(request.form["change"])

    action = request.form["action"]


    conn = get_db()

    cursor = conn.cursor()



    cursor.execute(
        "SELECT stock FROM products WHERE id=?",
        (id,)
    )


    current_stock = cursor.fetchone()[0]



    if action == "add":

        new_stock = current_stock + amount



    else:

        new_stock = current_stock - amount


        if new_stock < 0:

            conn.close()

            flash(
                "Error: Stock cannot become negative!",
                "error"
            )

            return redirect("/")



    cursor.execute(
        "UPDATE products SET stock=? WHERE id=?",
        (new_stock,id)
    )


    conn.commit()

    conn.close()


    flash(
        "Stock updated successfully!",
        "success"
    )


    return redirect("/")





@app.route("/delete/<int:id>")
def delete_product(id):

    conn = get_db()

    cursor = conn.cursor()


    cursor.execute(
        "DELETE FROM products WHERE id=?",
        (id,)
    )


    conn.commit()

    conn.close()


    flash(
        "Product deleted successfully!",
        "success"
    )


    return redirect("/")





if __name__ == "__main__":

    init_db()

    app.run(debug=True)