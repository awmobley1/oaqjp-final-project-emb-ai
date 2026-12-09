from flask import Flask

app = Flask(__name__)

from EmotionDetection import routes  # Import routes to register URL endpoints