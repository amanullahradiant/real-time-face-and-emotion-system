import os
import cv2

def create_folder_if_not_exists(folder_path):
    """Create folder if it doesn't exist"""
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
        print(f"Created folder: {folder_path}")

def draw_text_on_frame(frame, text, position, color=(0, 255, 0), thickness=2):
    """Helper to put text on OpenCV frame"""
    cv2.putText(frame, text, position, cv2.FONT_HERSHEY_SIMPLEX, 
                0.8, color, thickness, cv2.LINE_AA)