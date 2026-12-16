import hashlib, hmac, os, base64, secrets
from functools import wraps
from flask import request, jsonify, g
from db import get_db

def hash_password(password):
    salt=os.urandom(16)
    digest=hashlib.pbkdf2_hmac('sha256',password.encode(),salt,260000)
    return base64.b64encode(salt+digest).decode()

def verify_password(password, stored):
    try:
        raw=base64.b64decode(stored); salt,digest=raw[:16],raw[16:]
        check=hashlib.pbkdf2_hmac('sha256',password.encode(),salt,260000)
        return hmac.compare_digest(digest,check)
    except Exception: return False

def create_token(): return secrets.token_urlsafe(32)

def require_auth(fn):
    @wraps(fn)
    def wrapper(*args,**kwargs):
        header=request.headers.get('Authorization','')
        token=header.removeprefix('Bearer ').strip()
        if not token: return jsonify(message='Please log in to continue.'),401
        conn=get_db()
        try:
            with conn.cursor() as cur:
                cur.execute('SELECT id,name,email FROM users WHERE api_token=%s',(token,))
                user=cur.fetchone()
            if not user: return jsonify(message='Invalid or expired session.'),401
            g.current_user=user
        finally: conn.close()
        return fn(*args,**kwargs)
    return wrapper
