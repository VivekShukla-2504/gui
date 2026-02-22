from flask import Flask, render_template, request, session, flash, redirect, url_for

app = Flask(__name__)

# Sample products data
products = [
    {
        'id': 1,
        'name': 'Product 1',
        'price': 10.99,
        'description': 'Lorem ipsum dolor sit amet, consectetur adipiscing elit.'
    },
    {
        'id': 2,
        'name': 'Product 2',
        'price': 19.99,
        'description': 'Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.'
    },
    {
        'id': 3,
        'name': 'Product 3',
        'price': 14.99,
        'description': 'Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.'
    }
]

@app.route('/')
def index():
    return render_template('index.html', products=products)

@app.route('/product/<int:id>')
def product(id):
    product = None
    for p in products:
        if p['id'] == id:
            product = p
            break
    return render_template('product.html', product=product)

@app.route('/cart', methods=['GET', 'POST'])
def cart():
    if request.method == 'POST':
        # Get the product ID and quantity from the form
        product_id = int(request.form.get('product_id'))
        quantity = int(request.form.get('quantity'))
        
        # Find the product in the list
        product = None
        for p in products:
            if p['id'] == product_id:
                product = p
                break
        
        # Add the product to the cart session
        if 'cart' not in session:
            session['cart'] = {}
        if product_id not in session['cart']:
            session['cart'][product_id] = {'name': product['name'], 'price': product['price'], 'quantity': 0}
        session['cart'][product_id]['quantity'] += quantity
        
        flash('Product added to cart!')
        return redirect(url_for('cart'))
    
    return render_template('cart.html', cart=session.get('cart', {}))

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if request.method == 'POST':
        # Get the shipping details from the form
        name = request.form.get('name')
        email = request.form.get('email')
        address = request.form.get('address')
        
        # Validate the shipping details
        if not name or not email or not address:
            flash('Please enter your name, email, and address.')
            return redirect(url_for('checkout'))
        
        # Send the order confirmation email
        # (code to send email goes here)
        
        # Clear the cart session
        session.pop('cart', None)
        
        flash('Thank you for your order!')
        return redirect(url_for('index'))
    
    return render_template('checkout.html')

if __name__ == '__main__':
    app.secret_key = 'secret'
    app.run(debug=True)
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
from flask import Flask, render_template, request

app = Flask(__name__)

# Sample products data
products = [
    {
        'id': 1,
        'name': 'Product 1',
        'price': 10.99,
        'description': 'Lorem ipsum dolor sit amet, consectetur adipiscing elit.'
    },
    {
        'id': 2,
        'name': 'Product 2',
        'price': 19.99,
        'description': 'Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.'
    },
    {
        'id': 3,
        'name': 'Product 3',
        'price': 14.99,
        'description': 'Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.'
    }
]

@app.route('/')
def index():
    return render_template('index.html', products=products)

@app.route('/product/<int:id>')
def product(id):
    product = None
    for p in products:
        if p['id'] == id:
            product = p
            break
    return render_template('product.html', product=product)

@app.route('/cart', methods=['GET', 'POST'])
def cart():
    if request.method == 'POST':
        # Get the product ID and quantity from the form
        product_id = int(request.form.get('product_id'))
        quantity = int(request.form.get('quantity'))
        
        # Find the product in the list
        product = None
        for p in products:
            if p['id'] == product_id:
                product = p
                break
        
        # Add the product to the cart session
        if 'cart' not in session:
            session['cart'] = {}
        if product_id not in session['cart']:
            session['cart'][product_id] = {'name': product['name'], 'price': product['price'], 'quantity': 0}
        session['cart'][product_id]['quantity'] += quantity
        
        flash('Product added to cart!')
    
    return render_template('cart.html', cart=session.get('cart', {}))

if __name__ == '__main__':
    app.secret_key = 'secret'
    app.run(debug=True)
