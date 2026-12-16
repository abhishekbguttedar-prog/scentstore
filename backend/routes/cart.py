from flask import Blueprint, request, jsonify, g
from db import get_db
from auth_utils import require_auth
bp=Blueprint('cart',__name__)

@bp.get('')
@require_auth
def get_cart():
    conn=get_db()
    try:
        with conn.cursor() as cur:
            cur.execute('''SELECT ci.product_id,p.name,p.brand,ci.quantity,p.price AS unit_price,(ci.quantity*p.price) AS line_total FROM cart_items ci JOIN products p ON p.id=ci.product_id WHERE ci.user_id=%s ORDER BY ci.id''',(g.current_user['id'],)); items=cur.fetchall()
        return jsonify(items=items,total=sum(float(i['line_total']) for i in items))
    finally: conn.close()

@bp.post('/items')
@require_auth
def add_item():
    data=request.get_json(silent=True) or {}; pid=data.get('product_id'); qty=data.get('quantity',1)
    if not isinstance(pid,int) or not isinstance(qty,int) or qty<1 or qty>20: return jsonify(message='Invalid product or quantity.'),400
    conn=get_db()
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute('SELECT stock_quantity FROM products WHERE id=%s AND is_active=TRUE',(pid,)); p=cur.fetchone()
                if not p: return jsonify(message='Perfume not found.'),404
                if p['stock_quantity']<qty: return jsonify(message='Not enough stock available.'),409
                cur.execute('''INSERT INTO cart_items(user_id,product_id,quantity) VALUES(%s,%s,%s) ON CONFLICT(user_id,product_id) DO UPDATE SET quantity=cart_items.quantity+EXCLUDED.quantity''',(g.current_user['id'],pid,qty))
        return jsonify(message='Added to cart.'),201
    finally: conn.close()

@bp.delete('/items/<int:product_id>')
@require_auth
def remove_item(product_id):
    conn=get_db()
    try:
        with conn:
            with conn.cursor() as cur: cur.execute('DELETE FROM cart_items WHERE user_id=%s AND product_id=%s',(g.current_user['id'],product_id))
        return jsonify(message='Item removed.')
    finally: conn.close()
