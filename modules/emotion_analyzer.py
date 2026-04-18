from deepface import DeepFace
from config import EMOTION_ACTIONS

class EmotionAnalyzer:
    def analyze(self, frame):
        """Returns dominant emotion and confidence dict"""
        try:
            result = DeepFace.analyze(
                img_path=frame,
                actions=EMOTION_ACTIONS,
                enforce_detection=False,
                silent=True
            )
            
            if isinstance(result, list):
                result = result[0]
            
            dominant = result['dominant_emotion']
            emotion_dict = result['emotion']  # e.g. {'happy': 87.3, 'sad': 5.2, ...}
            
            return dominant, emotion_dict
            
        except Exception as e:
            print(f"Emotion analysis error: {e}")
            return "neutral", {}