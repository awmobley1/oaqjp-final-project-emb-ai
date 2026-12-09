from flask import Blueprint, request, jsonify

routes = Blueprint('routes', __name__)

# Placeholder function for emotion detection logic
def detect_emotion(text):
    # Replace this with your actual emotion detection code
    if "happy" in text.lower():
        return "happy"
    elif "sad" in text.lower():
        return "sad"
    else:
        return "neutral"

@routes.route('/detect_emotion', methods=['POST'])
def emotion_detection():
    data = request.get_json()
    text = data.get('text', '')
    emotion = detect_emotion(text)
    return jsonify({'emotion': emotion})