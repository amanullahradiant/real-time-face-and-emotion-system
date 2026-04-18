import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_PATH = os.path.join(BASE_DIR, "database", "faces")

# DeepFace settings
MODEL_NAME = "VGG-Face"          
DETECTOR_BACKEND = "opencv"      
EMOTION_ACTIONS = ["emotion"]

# GUI and Camera settings
CAMERA_INDEX = 0
WINDOW_NAME = "Face & Emotion Recognition System"
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# Response examples 
RESPONSES = {
    "happy": {
        "default": "You look happy today! What's making you smile? 😊",
        "personal": "Hey {name}, you seem very happy! Great to see you!"
    },
    "sad": {
        "default": "You seem a bit sad. Everything okay? I'm here to listen.",
        "personal": "Hey {name}, you look sad today. Want to talk about it?"
    },
    "neutral": {
        "default": "Hello! How are you feeling today?",
        "personal": "Hi {name}! Nice to see you again."
    },
    "angry": {
        "default": "You seem angry. Take a deep breath! 😠", 
        "personal": "Hey {name}, everything okay?"
    },
    "fear": {
        "default": "You look scared. Is everything alright?", 
        "personal": "Hey {name}, no worries, I'm here."
    },
    "surprise": {
        "default": "Wow, you look surprised! 😲", 
        "personal": "Hey {name}, something surprised you?"
    },
}