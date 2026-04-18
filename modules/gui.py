import tkinter as tk
from tkinter import messagebox, simpledialog
from PIL import Image, ImageTk
import cv2
from utils.helpers import draw_text_on_frame
from config import WINDOW_NAME

class FaceEmotionGUI:
    def __init__(self, camera, recognizer, emotion_analyzer, response_gen):
        self.camera = camera
        self.recognizer = recognizer
        self.emotion_analyzer = emotion_analyzer
        self.response_gen = response_gen
        
        self.root = tk.Tk()
        self.root.title("Face & Emotion Recognition System")
        self.root.geometry("1100x700")
        self.root.configure(bg="#f0f0f0")
        
        # Video frame (left side)
        self.video_label = tk.Label(self.root, bg="black")
        self.video_label.pack(side=tk.LEFT, padx=10, pady=10)
        
        # Right side - Info Panel
        self.info_frame = tk.Frame(self.root, bg="#f0f0f0", width=400)
        self.info_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)
        
        tk.Label(self.info_frame, text="Analysis Result", font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=10)
        
        self.status_label = tk.Label(self.info_frame, text="Camera Stopped", font=("Arial", 12), fg="red", bg="#f0f0f0")
        self.status_label.pack(pady=5)
        
        self.name_label = tk.Label(self.info_frame, text="Name: -", font=("Arial", 12), bg="#f0f0f0")
        self.name_label.pack(pady=5)
        
        self.emotion_label = tk.Label(self.info_frame, text="Emotion: -", font=("Arial", 12), bg="#f0f0f0")
        self.emotion_label.pack(pady=5)
        
        self.response_label = tk.Label(self.info_frame, text="", font=("Arial", 11), wraplength=350, justify="left", bg="#f0f0f0")
        self.response_label.pack(pady=10)
        
        # Buttons
        btn_frame = tk.Frame(self.info_frame, bg="#f0f0f0")
        btn_frame.pack(pady=20)
        
        self.start_btn = tk.Button(btn_frame, text="▶ Start Camera", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", width=15, command=self.start_camera)
        self.start_btn.grid(row=0, column=0, padx=5, pady=5)
        
        self.stop_btn = tk.Button(btn_frame, text="⏹ Stop Camera", font=("Arial", 12, "bold"), bg="#f44336", fg="white", width=15, command=self.stop_camera, state="disabled")
        self.stop_btn.grid(row=0, column=1, padx=5, pady=5)
        
        self.register_btn = tk.Button(btn_frame, text="Register New User", font=("Arial", 12, "bold"), bg="#2196F3", fg="white", width=15, command=self.register_user, state="disabled")
        self.register_btn.grid(row=1, column=0, columnspan=2, pady=10)
        
        tk.Button(self.info_frame, text="👥 View All Users", command=self.view_users).pack(pady=5)
        
        self.registered_count_label = tk.Label(self.info_frame, text="Registered Users: 0", font=("Arial", 10), bg="#f0f0f0")
        self.registered_count_label.pack(pady=10)
        
        tk.Button(self.info_frame, text="❌ Quit", font=("Arial", 12), bg="#555", fg="white", command=self.quit_app).pack(pady=20)
        
        self.running = False
        self.current_frame = None
        self.update_registered_count()
    
    def update_registered_count(self):
        count = len(self.recognizer.get_registered_users())
        self.registered_count_label.config(text=f"Registered Users: {count}")
    
    def start_camera(self):
        self.running = True
        self.start_btn.config(state="disabled")
        self.stop_btn.config(state="normal")
        self.status_label.config(text="Camera Running - Analyzing...", fg="green")
        self.update_video()
    
    def stop_camera(self):
        self.running = False
        self.start_btn.config(state="normal")
        self.stop_btn.config(state="disabled")
        self.status_label.config(text="Camera Stopped", fg="red")
        self.register_btn.config(state="disabled")
        self.video_label.config(image="")
    
    def update_video(self):
        if not self.running:
            return
        
        frame = self.camera.get_frame()
        if frame is None:
            self.stop_camera()
            return
        
        display_frame = frame.copy()
        
        # Recognition + Emotion
        name, is_known = self.recognizer.recognize(frame)
        emotion, emotion_dict = self.emotion_analyzer.analyze(frame)
        confidence = round(emotion_dict.get(emotion, 0), 1) if emotion_dict else 0
        
        response = self.response_gen.generate(name if is_known else None, emotion)
        
        # Draw on video (name, emotion, box)
        color = (0, 255, 0) if is_known else (0, 0, 255)
        draw_text_on_frame(display_frame, f"Name: {name}", (20, 40), color)
        draw_text_on_frame(display_frame, f"Emotion: {emotion} ({confidence}%)", (20, 80), (255, 255, 0))
        
        # face box using OpenCV
        gray = cv2.cvtColor(display_frame, cv2.COLOR_BGR2GRAY)
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
        faces = face_cascade.detectMultiScale(gray, 1.1, 5)
        for (x, y, w, h) in faces:
            cv2.rectangle(display_frame, (x, y), (x+w, y+h), color, 2)
        
        # Convert to Tkinter format
        rgb_frame = cv2.cvtColor(display_frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(rgb_frame)
        imgtk = ImageTk.PhotoImage(image=img)
        
        self.video_label.imgtk = imgtk
        self.video_label.configure(image=imgtk)
        
        # Update info panel
        self.name_label.config(text=f"Name: {name}")
        self.emotion_label.config(text=f"Emotion: {emotion} ({confidence}%)")
        self.response_label.config(text=response)
        
        # Enable register button only for unknown persons
        if not is_known:
            self.register_btn.config(state="normal")
            self.status_label.config(text="Unknown Person Detected", fg="orange")
        else:
            self.register_btn.config(state="disabled")
            self.status_label.config(text="Known User Detected", fg="green")
        
        self.root.after(30, self.update_video)   # 30ms = ~33 FPS
    
    def register_user(self):
        name = simpledialog.askstring("Register New User", "Enter your name:", parent=self.root)
        if name and name.strip():
            frame = self.camera.get_frame()  # Capture current frame
            if frame is not None:
                success = self.recognizer.register_new_user(frame, name)
                if success:
                    messagebox.showinfo("Success", f"{name} has been registered!\nYou will be recognized from next time.")
                    self.update_registered_count()
                    self.register_btn.config(state="disabled")
    
    def view_users(self):
        users = self.recognizer.get_registered_users()
        if users:
            msg = "Registered Users:\n\n" + "\n".join([f"• {u}" for u in users])
        else:
            msg = "No users registered yet."
        messagebox.showinfo("Registered Users", msg)
    
    def quit_app(self):
        self.stop_camera()
        self.camera.release()
        self.root.destroy()
    
    def run(self):
        self.root.mainloop()