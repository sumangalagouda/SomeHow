import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'sumangala'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'mysql+pymysql://root:sumangala@localhost/farmguard_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or 'your_jwt_secret_key'
    CORS_ORIGINS = os.environ.get('CORS_ORIGINS') or '*'
    AI_API_KEY = os.environ.get('AI_API_KEY') or 'your_ai_api_key'