
from flask import Blueprint, jsonify
from db import get_db

bp = Blueprint('products', __name__)

@bp.get('')
def list_products():
    conn = get_db()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id, name, brand, category, description,
                       price, stock_quantity, image_url
                FROM products
                WHERE is_active = TRUE
                ORDER BY id
            """)
            products = cur.fetchall()

        return jsonify(products=products)
    finally:
        conn.close()


@bp.get('/<int:product_id>')
def product_detail(product_id):
    conn = get_db()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id, name, brand, category, description,
                       price, stock_quantity, image_url
                FROM products
                WHERE id = %s AND is_active = TRUE
            """, (product_id,))
            product = cur.fetchone()

        if not product:
            return jsonify(message='Perfume not found.'), 404

        return jsonify(product=product)
    finally:
        conn.close()

