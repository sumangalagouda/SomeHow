from flask import Blueprint, request, jsonify
from models.schema import User, ForumPost,HealthCalendarTask
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from config import Config
from auth.jwt import token_required

api = Blueprint('api', __name__)

# Database setup
engine = create_engine(Config.SQLALCHEMY_DATABASE_URI)
Session = sessionmaker(bind=engine)
session = Session()

@api.route('/auth/register', methods=['POST'])
def register():
    data = request.get_json()
    new_user = User(username=data['username'], password=data['password'])
    session.add(new_user)
    session.commit()
    return jsonify({"msg": "User registered successfully"}), 201

@api.route('/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    user = session.query(User).filter_by(username=data['username']).first()
    if user and user.verify_password(data['password']):
        access_token = create_access_token(identity=user.id)
        return jsonify(access_token=access_token), 200
    return jsonify({"msg": "Bad username or password"}), 401

@api.route('/profile', methods=['GET'])
@token_required
def get_profile():
    current_user = get_jwt_identity()
    user = session.query(User).filter_by(id=current_user).first()
    return jsonify({"username": user.username}), 200

@api.route('/posts', methods=['POST'])
@token_required
def create_post():
    data = request.get_json()
    new_post = Post(title=data['title'], content=data['content'], user_id=get_jwt_identity())
    session.add(new_post)
    session.commit()
    return jsonify({"msg": "Post created successfully"}), 201

@api.route('/market', methods=['GET'])
def get_market_listings():
    listings = session.query(MarketListing).all()
    return jsonify([listing.to_dict() for listing in listings]), 200

@api.route('/health-tasks', methods=['POST'])
@token_required
def create_health_task():
    data = request.get_json()
    new_task = HealthTask(title=data['title'], description=data['description'], user_id=get_jwt_identity())
    session.add(new_task)
    session.commit()
    return jsonify({"msg": "Health task created successfully"}), 201

@api.route('/ai/predict', methods=['POST'])
@token_required
def ai_predict():
    data = request.get_json()
    # Call AI flow logic here
    prediction = some_ai_function(data)
    return jsonify({"prediction": prediction}), 200

@api.route('/upload', methods=['POST'])
@token_required
def upload_file():
    file = request.files['file']
    # Handle file upload logic here
    return jsonify({"msg": "File uploaded successfully"}), 201

api_blueprint = api