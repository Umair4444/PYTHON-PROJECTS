import customtkinter as ctk
from PIL import Image, ImageTk

class CameraPanel(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        
        self.label = ctk.CTkLabel(self, text="Camera Feed", font=("Helvetica", 16))
        self.label.pack(pady=10)
        
        self.video_label = ctk.CTkLabel(self, text="")
        self.video_label.pack(expand=True, fill="both", padx=10, pady=10)

    def update_image(self, cv_img):
        """Updates the image on the label"""
        rgb_img = cv_img # Assuming already RGB from main loop
        img = Image.fromarray(rgb_img)
        imgtk = ImageTk.PhotoImage(image=img)
        self.video_label.configure(image=imgtk)
        self.video_label._image = imgtk

class DataPanel(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        
        self.title = ctk.CTkLabel(self, text="Real-time Analysis", font=("Helvetica", 20, "bold"))
        self.title.pack(pady=20, padx=20)
        
        # Hand Count Section
        self.count_frame = self.create_data_row("Hands Detected:", "0")
        self.count_frame.pack(fill="x", padx=20, pady=10)

        self.hands_container = ctk.CTkFrame(self, fg_color="transparent")
        self.hands_container.pack(fill="both", expand=True)
        
        self.hand_widgets = []
        for i in range(2): # Max 2 hands
            frame = ctk.CTkFrame(self.hands_container, corner_radius=10)
            frame.pack(fill="x", padx=10, pady=10)
            
            label = ctk.CTkLabel(frame, text=f"Hand {i+1}", font=("Helvetica", 14, "bold"))
            label.pack(pady=5)
            
            sign_row = self.create_data_row("Sign:", "N/A", master=frame)
            sign_row.pack(fill="x", padx=10)
            
            obj_row = self.create_data_row("Object:", "N/A", master=frame)
            obj_row.pack(fill="x", padx=10)
            
            color_row = self.create_data_row("Color:", "N/A", master=frame)
            color_row.pack(fill="x", padx=10, pady=(0, 10))
            
            self.hand_widgets.append({
                "frame": frame,
                "sign": sign_row.val_label,
                "object": obj_row.val_label,
                "color": color_row.val_label
            })

    def create_data_row(self, label_text, initial_val, master=None):
        if master is None: master = self
        frame = ctk.CTkFrame(master, fg_color="transparent")
        lbl = ctk.CTkLabel(frame, text=label_text, font=("Helvetica", 12), text_color="gray")
        lbl.pack(side="left")
        val = ctk.CTkLabel(frame, text=initial_val, font=("Helvetica", 12, "bold"))
        val.pack(side="right")
        frame.val_label = val 
        return frame

    def update_data(self, all_data):
        self.count_frame.val_label.configure(text=str(len(all_data)))
        
        for i in range(2):
            if i < len(all_data):
                data = all_data[i]
                self.hand_widgets[i]["frame"].configure(border_width=2, border_color="green")
                self.hand_widgets[i]["sign"].configure(text=f"{data['hand']}: {data['gesture']}")
                
                obj = data['object']
                self.hand_widgets[i]["object"].configure(text=obj.get('status', 'N/A'))
                self.hand_widgets[i]["color"].configure(text=obj.get('color', 'N/A'))
            else:
                self.hand_widgets[i]["frame"].configure(border_width=0)
                self.hand_widgets[i]["sign"].configure(text="N/A")
                self.hand_widgets[i]["object"].configure(text="N/A")
                self.hand_widgets[i]["color"].configure(text="N/A")
