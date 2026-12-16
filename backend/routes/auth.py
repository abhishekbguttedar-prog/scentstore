from flask import Blueprint, request, jsonify
from db import get_db
from auth_utils import hash_password, verify_password, create_token
bp=Blueprint('auth',__name__)

@bp.post('/register')
def register():
    data=request.get_json(silent=True) or {}; name=str(data.get('name','')).strip(); email=str(data.get('email','')).strip().lower(); password=str(data.get('password',''))
    if not name or len(name)>100 or '@' not in email or len(password)<8: return jsonify(message='Enter a valid name, email and password (at least 8 characters).'),400
    token=create_token(); conn=get_db()
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute('INSERT INTO users(name,email,password_hash,api_token) VALUES(%s,%s,%s,%s) RETURNING id,name,email',(name,email,hash_password(password),token)); user=cur.fetchone()
        return jsonify(message='Account created.',user=user,token=token),201
    except Exception as exc:
        if getattr(exc,'pgcode',None)=='23505': return jsonify(message='An account with this email already exists.'),409
        raise
    finally: conn.close()

@bp.post('/login')
def login():
    data=request.get_json(silent=True) or {}; email=str(data.get('email','')).strip().lower(); password=str(data.get('password','')); conn=get_db()
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute('SELECT id,name,email,password_hash FROM users WHERE email=%s',(email,)); user=cur.fetchone()
                if not user or not verify_password(password,user['password_hash']): return jsonify(message='Invalid email or password.'),401
                token=create_token(); cur.execute('UPDATE users SET api_token=%s WHERE id=%s',(token,user['id']))
        return jsonify(message='Login successful.',user={'id':user['id'],'name':user['name'],'email':user['email']},token=token)
    finally: conn.close()
