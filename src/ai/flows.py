from flask import jsonify
from flask_jwt_extended import jwt_required
import requests

class AIFlows:
    @staticmethod
    @jwt_required()
    def predict_disease(data):
        # Logic to interact with the AI model for disease prediction
        response = requests.post("https://api.genkit.ai/disease-prediction", json=data)
        return jsonify(response.json()), response.status_code

    @staticmethod
    @jwt_required()
    def generate_health_calendar(user_id):
        # Logic to generate a health calendar for the user
        response = requests.post(f"https://api.genkit.ai/health-calendar/{user_id}")
        return jsonify(response.json()), response.status_code

    @staticmethod
    @jwt_required()
    def summarize_forum_post(post_id):
        # Logic to summarize a forum post using AI
        response = requests.post(f"https://api.genkit.ai/summarize-post/{post_id}")
        return jsonify(response.json()), response.status_code