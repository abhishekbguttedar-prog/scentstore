from flask import Flask, jsonify
from config import Config
from routes.auth import bp as auth_bp
from routes.products import bp as products_bp
from routes.cart import bp as cart_bp
from routes.orders import bp as orders_bp

app=Flask(__name__)
app.config.from_object(Config)
app.register_blueprint(auth_bp,url_prefix='/api/auth')
app.register_blueprint(products_bp,url_prefix='/api/products')
app.register_blueprint(cart_bp,url_prefix='/api/cart')
app.register_blueprint(orders_bp,url_prefix='/api/orders')

@app.get('/api/health')
def health(): return jsonify(status='ok',service='scentstore-backend')

@app.errorhandler(500)
def internal_error(_error): return jsonify(message='An internal server error occurred.'),500

if __name__=='__main__': app.run(host='0.0.0.0',port=5000,debug=False)
