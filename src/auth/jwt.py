from datetime import datetime, timedelta
import jwt
from flask import current_app, request, g, jsonify
from functools import wraps

def configure_jwt(app):
    app.config['JWT_SECRET_KEY'] = 'sumangala'  # Use a secure key in production

def encode_jwt(payload):
    return jwt.encode(payload, current_app.config['JWT_SECRET_KEY'], algorithm="HS256")

def decode_jwt(token):
    return jwt.decode(token, current_app.config['JWT_SECRET_KEY'], algorithms=["HS256"])

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        if 'Authorization' in request.headers:
            token = request.headers['Authorization'].split(" ")[1]
        if not token:
            return jsonify({'message': 'Token is missing!'}), 401
        try:
            data = decode_jwt(token)
            g.user_id = data['user_id']
            g.role = data['role']
        except Exception:
            return jsonify({'message': 'Token is invalid!'}), 401
        return f(*args, **kwargs)
    return decorated