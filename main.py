from modules.camera import Camera
from modules.face_recognizer import FaceRecognizer
from modules.emotion_analyzer import EmotionAnalyzer
from modules.response_generator import ResponseGenerator
from modules.gui import FaceEmotionGUI

def main():
    print("🚀 Starting Face & Emotion Recognition System...")
    
    camera = Camera()
    recognizer = FaceRecognizer()
    emotion_analyzer = EmotionAnalyzer()
    response_gen = ResponseGenerator()
    
    gui = FaceEmotionGUI(camera, recognizer, emotion_analyzer, response_gen)
    gui.run()

if __name__ == "__main__":
    main()