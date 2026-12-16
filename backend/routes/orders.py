from flask import Blueprint, request, jsonify, g
from db import get_db
from auth_utils import require_auth
bp=Blueprint('orders',__name__)

@bp.post('')
@require_auth
def create_order():
    data=request.get_json(silent=True) or {}; full_name=str(data.get('full_name','')).strip(); phone=str(data.get('phone','')).strip(); address=str(data.get('address','')).strip()
    if not full_name or not phone or len(address)<10: return jsonify(message='Please provide your name, phone and full delivery address.'),400
    conn=get_db()
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute('''SELECT ci.product_id,ci.quantity,p.price,p.stock_quantity FROM cart_items ci JOIN products p ON p.id=ci.product_id WHERE ci.user_id=%s FOR UPDATE OF p''',(g.current_user['id'],)); items=cur.fetchall()
                if not items: return jsonify(message='Your cart is empty.'),400
                if any(i['quantity']>i['stock_quantity'] for i in items): return jsonify(message='One or more items no longer have enough stock.'),409
                total=sum(i['quantity']*i['price'] for i in items)
                cur.execute('INSERT INTO orders(user_id,full_name,phone,delivery_address,total_amount) VALUES(%s,%s,%s,%s,%s) RETURNING id',(g.current_user['id'],full_name,phone,address,total)); order_id=cur.fetchone()['id']
                for item in items:
                    cur.execute('INSERT INTO order_items(order_id,product_id,quantity,unit_price) VALUES(%s,%s,%s,%s)',(order_id,item['product_id'],item['quantity'],item['price']))
                    cur.execute('UPDATE products SET stock_quantity=stock_quantity-%s WHERE id=%s',(item['quantity'],item['product_id']))
                cur.execute('DELETE FROM cart_items WHERE user_id=%s',(g.current_user['id'],))
        return jsonify(message='Order placed.',order_id=order_id),201
    finally: conn.close()

@bp.get('')
@require_auth
def list_orders():
    conn=get_db()
    try:
        with conn.cursor() as cur: cur.execute('SELECT id,status,total_amount,created_at FROM orders WHERE user_id=%s ORDER BY created_at DESC',(g.current_user['id'],)); orders=cur.fetchall()
        for o in orders: o['total_amount']=float(o['total_amount'])
        return jsonify(orders=orders)
    finally: conn.close()
