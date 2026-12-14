from flask import Flask

app = Flask(__name__)

# Import the emotion_detector function explicitly if needed in this file
from EmotionDetection.emotion_detection import emotion_detector

# Import routes to register URL endpoints that use emotion_detector
from EmotionDetection import routes