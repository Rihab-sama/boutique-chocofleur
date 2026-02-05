
from flask import Flask, render_template, request, redirect, url_for, session, jsonify

app = Flask(__name__)
app.secret_key = 'luxuryflowershop2026'

# --- Données produits (exemple simple) ---
PRODUCTS = [
    {"id": 1, "name": "Classic Red Roses", "price": 85, "category": "fleurs", "img": "roses.png"},
    {"id": 2, "name": "Pink Peony Dream", "price": 95, "category": "fleurs", "img": "peony.png"},
    {"id": 3, "name": "Royal Tulips", "price": 48, "category": "fleurs", "img": "tulips.png"},
    {"id": 4, "name": "Midnight Truffles", "price": 45, "category": "chocolats", "img": "truffles.png"},
    {"id": 5, "name": "The Royal Gift Set", "price": 255, "category": "chocolats", "img": "giftset.png"},
]

def get_cart():
    return session.get('cart', {})

def save_cart(cart):
    session['cart'] = cart

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/flowers')
def flowers():
    return render_template('flowers.html', products=PRODUCTS)

@app.route('/cart')
def cart():
    cart = get_cart()
    cart_items = []
    total = 0
    for pid, qty in cart.items():
        prod = next((p for p in PRODUCTS if str(p['id']) == pid), None)
        if prod:
            item = prod.copy()
            item['qty'] = qty
            item['subtotal'] = qty * prod['price']
            cart_items.append(item)
            total += item['subtotal']
    return render_template('cart.html', cart_items=cart_items, total=total)

@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    pid = request.form.get('product_id')
    cart = get_cart()
    cart[pid] = cart.get(pid, 0) + 1
    save_cart(cart)
    return jsonify({'success': True, 'cart_count': sum(cart.values())})

@app.route('/remove_from_cart', methods=['POST'])
def remove_from_cart():
    pid = request.form.get('product_id')
    cart = get_cart()
    if pid in cart:
        del cart[pid]
    save_cart(cart)
    return jsonify({'success': True, 'cart_count': sum(cart.values())})

@app.route('/update_cart_qty', methods=['POST'])
def update_cart_qty():
    pid = request.form.get('product_id')
    action = request.form.get('action')
    cart = get_cart()
    
    if pid in cart:
        if action == 'increase':
            cart[pid] += 1
        elif action == 'decrease':
            cart[pid] -= 1
            if cart[pid] <= 0:
                del cart[pid]
    
    save_cart(cart)
    return redirect(url_for('cart'))

@app.route('/checkout')
def checkout():
    cart = get_cart()
    cart_items = []
    total = 0
    for pid, qty in cart.items():
        prod = next((p for p in PRODUCTS if str(p['id']) == pid), None)
        if prod:
            item = prod.copy()
            item['qty'] = qty
            item['subtotal'] = qty * prod['price']
            cart_items.append(item)
            total += item['subtotal']
    return render_template('checkout.html', cart_items=cart_items, total=total)

@app.route('/clear_cart')
def clear_cart():
    session['cart'] = {}
    return redirect(url_for('cart'))

if __name__ == '__main__':
    app.run(debug=True)
