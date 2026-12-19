import cv2
import mediapipe as mp
import numpy as np

class HandTracker:
    def __init__(self, static_image_mode=False, max_num_hands=2, min_detection_confidence=0.7, min_tracking_confidence=0.5):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=static_image_mode,
            max_num_hands=max_num_hands,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence
        )
        self.mp_draw = mp.solutions.drawing_utils
        self.tip_ids = [4, 8, 12, 16, 20]

    def find_hands(self, img, draw=True):
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(img_rgb)

        if self.results.multi_hand_landmarks:
            for hand_lms in self.results.multi_hand_landmarks:
                if draw:
                    self.mp_draw.draw_landmarks(img, hand_lms, self.mp_hands.HAND_CONNECTIONS)
        return img

    def get_landmarks(self, img, hand_idx=0):
        lm_list = []
        if self.results.multi_hand_landmarks and hand_idx < len(self.results.multi_hand_landmarks):
            my_hand = self.results.multi_hand_landmarks[hand_idx]
            for id, lm in enumerate(my_hand.landmark):
                h, w, c = img.shape
                cx, cy = int(lm.x * w), int(lm.y * h)
                lm_list.append([id, cx, cy, lm.z])
        return lm_list

    def get_hand_info(self, img):
        """Returns list of hands, each with label (Left/Right), lm_list, and gesture"""
        hands_data = []
        if self.results.multi_hand_landmarks:
            for i, hand_lms in enumerate(self.results.multi_hand_landmarks):
                # Handedness
                label = self.results.multi_handedness[i].classification[0].label
                
                # Landmarks
                lm_list = []
                for id, lm in enumerate(hand_lms.landmark):
                    h, w, c = img.shape
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    lm_list.append([id, cx, cy, lm.z])
                
                # Gesture
                gesture = self.get_gesture(lm_list, label)
                
                hands_data.append({
                    "label": label,
                    "lm_list": lm_list,
                    "gesture": gesture
                })
        return hands_data

    def get_gesture(self, lm_list, label="Right"):
        if not lm_list:
            return "No Hand"

        fingers = []
        
        # Thumb
        # If Right Hand: Thumb tip (4) is to the left of IP joint (3) if open (when palm is towards us)
        # Wait, MediaPipe labels are often mirrored. Let's use relative x distance.
        if label == "Right":
            if lm_list[self.tip_ids[0]][1] < lm_list[self.tip_ids[0]-1][1]:
                fingers.append(1)
            else:
                fingers.append(0)
        else: # Left Hand
            if lm_list[self.tip_ids[0]][1] > lm_list[self.tip_ids[0]-1][1]:
                fingers.append(1)
            else:
                fingers.append(0)

        # 4 Fingers
        for id in range(1, 5):
            if lm_list[self.tip_ids[id]][2] < lm_list[self.tip_ids[id]-2][2]:
                fingers.append(1)
            else:
                fingers.append(0)

        total_fingers = fingers.count(1)
        
        if total_fingers == 0:
            return "Fist"
        elif total_fingers == 1 and fingers[1] == 1:
            return "One"
        elif total_fingers == 2 and fingers[1] == 1 and fingers[2] == 1:
            return "Victory"
        elif total_fingers == 5:
            return "Open Palm"
        else:
            return f"Counting: {total_fingers}"
