import cv2
import customtkinter as ctk
from vision.hand_tracker import HandTracker
from vision.object_analyzer import ObjectAnalyzer
from ui.components import CameraPanel, DataPanel
import threading
from PIL import Image

class HandSignApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Hand Sign & Object Analyzer")
        self.geometry("1100x700")
        
        # Appearance
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # Layout
        self.grid_columnconfigure(0, weight=3)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Components
        self.camera_panel = CameraPanel(self)
        self.camera_panel.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")

        self.data_panel = DataPanel(self)
        self.data_panel.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")

        # Vision Logic
        self.tracker = HandTracker()
        self.analyzer = ObjectAnalyzer()
        
        self.cap = cv2.VideoCapture(0)
        self.running = True
        
        # Start background thread for processing
        self.thread = threading.Thread(target=self.process_camera, daemon=True)
        self.thread.start()

        self.protocol("WM_DELETE_WINDOW", self.on_closing)

    def process_camera(self):
        while self.running:
            success, frame = self.cap.read()
            if not success:
                continue

            frame = cv2.flip(frame, 1)
            
            # 1. Detect Hand
            frame = self.tracker.find_hands(frame)
            hands_info = self.tracker.get_hand_info(frame)
            
            all_data = []
            
            # 2. Process each hand
            for hand in hands_info:
                lm_list = hand['lm_list']
                gesture = hand['gesture']
                label = hand['label']
                
                # 3. Analyze Object in this hand
                obj_data = self.analyzer.analyze_object_in_hand(frame, lm_list)
                
                # 4. Draw Overlays
                if obj_data and obj_data.get('status') == "Detected":
                    x, y, w, h = obj_data['bbox']
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                    cv2.putText(frame, f"Obj: {obj_data['color']}", (x, y-10), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                
                # Add label near hand
                if lm_list:
                    cv2.putText(frame, f"{label}: {gesture}", (lm_list[0][1], lm_list[0][2]-20),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)

                all_data.append({
                    "hand": label,
                    "gesture": gesture,
                    "object": obj_data
                })

            # Convert BGR to RGB for UI
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # 5. Update UI
            self.after(10, self.update_ui, frame_rgb, all_data)

    def update_ui(self, frame_rgb, all_data):
        self.camera_panel.update_image(frame_rgb)
        self.data_panel.update_data(all_data)

    def on_closing(self):
        self.running = False
        self.cap.release()
        self.destroy()

if __name__ == "__main__":
    app = HandSignApp()
    app.mainloop()
