from flask import Flask, render_template, abort

app = Flask(__name__)

# Sample product data
products = [
    {
        "id": 1,
        "name": "Smartphone",
        "price": 20000,
        "image": "phone.jpg",
        "description": "High performance smartphone with great camera."
    },
    {
        "id": 2,
        "name": "Laptop",
        "price": 55000,
        "image": "laptop.jpg",
        "description": "Powerful laptop for work and gaming."
    },
    {
        "id": 3,
        "name": "Headphones",
        "price": 3000,
        "image": "headphones.jpg",
        "description": "Noise cancelling wireless headphones."
    }
]

# Home page - product list
@app.route("/")
def index():
    return render_template("index.html", products=products)

# Product details page
@app.route("/product/<int:product_id>")
def product_detail(product_id):
    product = next((p for p in products if p["id"] == product_id), None)
    
    if product is None:
        abort(404)
    
    return render_template("product.html", product=product)

if __name__ == "__main__":
    app.run(debug=True)
