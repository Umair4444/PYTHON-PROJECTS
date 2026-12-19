import cv2
import numpy as np

class ObjectAnalyzer:
    def __init__(self):
        pass

    def analyze_object_in_hand(self, img, lm_list):
        """
        Analyzes objects held in the hand by looking at the palm area.
        """
        if not lm_list or len(lm_list) < 21:
            return {"status": "No Hand", "color": "N/A", "relative_size": 0.0}

        # Define ROI based on hand landmarks (Palm area)
        # Landmarks: 0 (Wrist), 5 (Index base), 9 (Middle base), 13 (Ring base), 17 (Pinky base)
        palm_points = np.array([
            [lm_list[0][1], lm_list[0][2]],
            [lm_list[5][1], lm_list[5][2]],
            [lm_list[9][1], lm_list[9][2]],
            [lm_list[13][1], lm_list[13][2]],
            [lm_list[17][1], lm_list[17][2]]
        ])
        
        # Create a bounding box for the palm + some padding for the object
        x_min, y_min = np.min(palm_points, axis=0)
        x_max, y_max = np.max(palm_points, axis=0)
        
        padding = 50
        x = max(0, int(x_min - padding))
        y = max(0, int(y_min - padding))
        w = min(img.shape[1] - x, int((x_max - x_min) + 2 * padding))
        h = min(img.shape[0] - y, int((y_max - y_min) + 2 * padding))

        roi = img[y:y+h, x:x+w]
        if roi.size == 0:
            return {"status": "ROI Error", "color": "N/A", "relative_size": 0.0}

        # Enhanced Color Segmentation
        hsv_roi = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
        
        # Multi-range skin detection for better robustness
        lower_skin1 = np.array([0, 30, 60], dtype="uint8")
        upper_skin1 = np.array([25, 160, 255], dtype="uint8")
        lower_skin2 = np.array([160, 30, 60], dtype="uint8") # For reddish skin tones
        upper_skin2 = np.array([180, 160, 255], dtype="uint8")
        
        mask_skin1 = cv2.inRange(hsv_roi, lower_skin1, upper_skin1)
        mask_skin2 = cv2.inRange(hsv_roi, lower_skin2, upper_skin2)
        mask_skin = cv2.bitwise_or(mask_skin1, mask_skin2)
        
        # Mask out skin to find the object
        mask_object = cv2.bitwise_not(mask_skin)
        
        # Clean up mask
        kernel = np.ones((5,5), np.uint8)
        mask_object = cv2.morphologyEx(mask_object, cv2.MORPH_OPEN, kernel)
        mask_object = cv2.morphologyEx(mask_object, cv2.MORPH_CLOSE, kernel)
        
        # Find contours of the object
        contours, _ = cv2.findContours(mask_object, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        if not contours:
            return {"status": "No object", "color": "N/A", "relative_size": 0.0}

        # Get the largest contour (the object)
        cnt = max(contours, key=cv2.contourArea)
        area = cv2.contourArea(cnt)
        
        if area < 800: # Slightly higher threshold for noise
            return {"status": "Small/No object", "color": "N/A", "relative_size": 0.0}

        # Analyze Color
        mask = np.zeros(roi.shape[:2], np.uint8)
        cv2.drawContours(mask, [cnt], -1, 255, -1)
        mean_val = cv2.mean(roi, mask=mask)[:3]
        color_name = self.get_color_name(mean_val)

        # Estimate Size (Relative to hand reference)
        # Ref: distance between Wrist (0) and Middle Finger Base (9)
        ref_dist = np.linalg.norm(np.array([lm_list[0][1], lm_list[0][2]]) - np.array([lm_list[9][1], lm_list[9][2]]))
        rect = cv2.minAreaRect(cnt)
        obj_w, obj_h = rect[1]
        relative_size = (obj_w * obj_h) / (ref_dist**2)

        return {
            "color": color_name,
            "color_rgb": [int(mean_val[2]), int(mean_val[1]), int(mean_val[0])],
            "relative_size": round(relative_size, 2),
            "status": "Detected",
            "bbox": (x, y, w, h),
            "cnt": cnt + [x, y]
        }

    def get_color_name(self, bgr):
        b, g, r = bgr
        # More precise color naming
        if r > 150 and g < 100 and b < 100: return "Red"
        if g > 150 and r < 100 and b < 100: return "Green"
        if b > 150 and r < 100 and g < 100: return "Blue"
        if r > 150 and g > 150 and b < 100: return "Yellow"
        if r > 150 and b > 150 and g < 100: return "Magenta"
        if g > 150 and b > 150 and r < 100: return "Cyan"
        if r > 200 and g > 100 and b < 50: return "Orange"
        
        if r < 50 and g < 50 and b < 50: return "Black"
        if r > 200 and g > 200 and b > 200: return "White"
        
        if abs(r-g) < 30 and abs(g-b) < 30: return "Gray"
        
        return "Unknown"
