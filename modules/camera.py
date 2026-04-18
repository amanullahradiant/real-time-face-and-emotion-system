import cv2
from config import CAMERA_INDEX, FRAME_WIDTH, FRAME_HEIGHT

class Camera:
    def __init__(self):
        self.cap = cv2.VideoCapture(CAMERA_INDEX)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)
    
    def get_frame(self):
        """Read one frame from webcam"""
        ret, frame = self.cap.read()
        if not ret:
            return None
        return frame
    
    def release(self):
        """Release camera when done"""
        if self.cap.isOpened():
            self.cap.release()