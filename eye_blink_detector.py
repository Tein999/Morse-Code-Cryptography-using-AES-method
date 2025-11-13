"""
Eye Blink Detection Module using OpenCV and dlib
Implements Eye Aspect Ratio (EAR) calculation for blink detection
"""

import cv2
import dlib
import numpy as np
import imutils
from scipy.spatial import distance as dist
import time

class EyeBlinkDetector:
    def __init__(self):
        # Initialize dlib's face detector and facial landmark predictor
        self.detector = dlib.get_frontal_face_detector()
        self.predictor = dlib.shape_predictor("shape_predictor_68_face_landmarks.dat")
        
        # Eye aspect ratio constants
        self.EAR_THRESHOLD = 0.25  # Threshold for eye closure
        self.EAR_CONSEC_FRAMES = 3  # Number of consecutive frames for a blink
        self.LONG_BLINK_FRAMES = 8  # Frames for long blink (dash)
        
        # Initialize counters
        self.blink_counter = 0
        self.total_blinks = 0
        self.ear_history = []
        self.blink_start_time = 0
        self.is_blinking = False
        
        # Last detected shape for visualization
        self.last_shape = None
        
        # Morse code timing
        self.short_blink_duration = 0.3  # seconds
        self.long_blink_duration = 0.8  # seconds
        
    def calculate_ear(self, eye_landmarks):
        """
        Calculate Eye Aspect Ratio (EAR) for a given eye
        """
        # Compute the euclidean distances between the two sets of vertical eye landmarks
        A = dist.euclidean(eye_landmarks[1], eye_landmarks[5])
        B = dist.euclidean(eye_landmarks[2], eye_landmarks[4])
        
        # Compute the euclidean distance between the horizontal eye landmarks
        C = dist.euclidean(eye_landmarks[0], eye_landmarks[3])
        
        # Compute the eye aspect ratio
        ear = (A + B) / (2.0 * C)
        return ear
    
    def get_eye_landmarks(self, shape):
        """
        Extract eye landmarks from facial landmarks
        """
        # Left eye landmarks (indices 36-41)
        left_eye = np.array([(shape.part(i).x, shape.part(i).y) for i in range(36, 42)])
        
        # Right eye landmarks (indices 42-47)
        right_eye = np.array([(shape.part(i).x, shape.part(i).y) for i in range(42, 48)])
        
        return left_eye, right_eye
    
    def detect_blink(self, frame):
        """
        Detect blinks in the given frame (optimized for performance)
        Returns: 'short', 'long', or None
        """
        # Convert frame to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = self.detector(gray)
        
        if len(faces) == 0:
            return None
            
        # Get the first face
        face = faces[0]
        
        # Get facial landmarks
        shape = self.predictor(gray, face)
        
        # Extract eye landmarks
        left_eye, right_eye = self.get_eye_landmarks(shape)
        
        # Calculate EAR for both eyes
        left_ear = self.calculate_ear(left_eye)
        right_ear = self.calculate_ear(right_eye)
        
        # Average the EAR for both eyes
        ear = (left_ear + right_ear) / 2.0
        
        # Add to history (reduced size for performance)
        self.ear_history.append(ear)
        if len(self.ear_history) > 5:  # Keep only last 5 frames for better performance
            self.ear_history.pop(0)
        
        # Check if eyes are closed
        if ear < self.EAR_THRESHOLD:
            if not self.is_blinking:
                self.is_blinking = True
                self.blink_start_time = time.time()
                self.blink_counter = 0
            self.blink_counter += 1
        else:
            if self.is_blinking:
                # Blink ended
                self.is_blinking = False
                blink_duration = time.time() - self.blink_start_time
                
                # Determine if it's a short or long blink
                if self.blink_counter >= self.EAR_CONSEC_FRAMES:
                    if blink_duration >= self.long_blink_duration:
                        self.total_blinks += 1
                        return 'long'  # Dash
                    elif blink_duration >= self.short_blink_duration:
                        self.total_blinks += 1
                        return 'short'  # Dot
        
        return None
    
    def draw_eye_landmarks(self, frame, shape):
        """
        Draw eye landmarks on the frame for visualization (simplified for performance)
        """
        # Skip drawing landmarks for better performance
        return frame
    
    def get_ear_value(self, frame):
        """
        Get current EAR value for display
        """
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.detector(gray)
        
        if len(faces) == 0:
            return 0.0
            
        face = faces[0]
        shape = self.predictor(gray, face)
        left_eye, right_eye = self.get_eye_landmarks(shape)
        
        left_ear = self.calculate_ear(left_eye)
        right_ear = self.calculate_ear(right_eye)
        
        return (left_ear + right_ear) / 2.0

    def draw_last_landmarks(self, frame):
        """
        Draw the last detected eye landmarks if available
        """
        if self.last_shape is None:
            return frame
        return self.draw_eye_landmarks(frame, self.last_shape)
