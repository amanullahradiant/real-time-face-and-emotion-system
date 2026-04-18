from deepface import DeepFace
import os
import cv2
from config import DATABASE_PATH, MODEL_NAME, DETECTOR_BACKEND
from utils.helpers import create_folder_if_not_exists

class FaceRecognizer:
    def __init__(self):
        create_folder_if_not_exists(DATABASE_PATH)
    
    def recognize(self, frame):
        """
        Returns: (name, is_known)
        name will be person's name or "Unknown"
        """
        try:
            results = DeepFace.find(
                img_path=frame,
                db_path=DATABASE_PATH,
                model_name=MODEL_NAME,
                detector_backend=DETECTOR_BACKEND,
                enforce_detection=False,
                silent=True
            )
            
            if isinstance(results, list) and len(results) > 0 and not results[0].empty:
                best_match = results[0].iloc[0]
                identity_path = best_match['identity']
                name = os.path.basename(os.path.dirname(identity_path))
                distance = best_match['distance']
                
                if distance < 0.40:   # adjust threshold
                    return name, True
            
            return "Unknown", False
            
        except Exception:
            return "Unknown", False
    
    def register_new_user(self, frame, name):
        if not name or name.strip() == "":
            return False
        
        person_folder = os.path.join(DATABASE_PATH, name.strip())
        create_folder_if_not_exists(person_folder)
        
        filename = os.path.join(person_folder, f"{name}_{len(os.listdir(person_folder)) + 1}.jpg")
        cv2.imwrite(filename, frame)
        print(f"Registered new user: {name}")
        return True
    
    def get_registered_users(self):
        """Return list of all registered names"""
        if not os.path.exists(DATABASE_PATH):
            return []
        return [folder for folder in os.listdir(DATABASE_PATH) 
                if os.path.isdir(os.path.join(DATABASE_PATH, folder))]