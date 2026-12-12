from flask import Flask
from EmotionDetection import routes, emotion_detector  # Import both routes and emotion_detector

app = Flask(__name__)
app.register_blueprint(routes)  # Register the routes blueprint