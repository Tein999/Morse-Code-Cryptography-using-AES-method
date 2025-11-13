"""
Simple Eye Blink Detection Module using OpenCV only
Alternative implementation that doesn't require dlib
Uses basic image processing techniques for blink detection
"""

import cv2
import numpy as np
import time

class SimpleEyeBlinkDetector:
    def __init__(self):
        # Load Haar cascade for eye detection
        self.eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
        
        # Blink detection parameters
        self.blink_threshold = 0.3  # Threshold for eye area change
        self.min_eye_area = 1000    # Minimum eye area
        self.max_eye_area = 10000   # Maximum eye area
        
        # Timing parameters
        self.short_blink_duration = 0.3  # seconds
        self.long_blink_duration = 0.8   # seconds
        
        # State tracking
        self.eye_areas = []
        self.blink_start_time = 0
        self.is_blinking = False
        self.total_blinks = 0
        self.last_blink_time = 0
        
    def detect_eyes(self, frame):
        """
        Detect eyes in the frame using Haar cascade
        """
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        eyes = self.eye_cascade.detectMultiScale(gray, 1.1, 4)
        return eyes
    
    def calculate_eye_area(self, eyes):
        """
        Calculate total eye area
        """
        if len(eyes) == 0:
            return 0
        
        total_area = 0
        for (x, y, w, h) in eyes:
            total_area += w * h
        
        return total_area
    
    def detect_blink(self, frame):
        """
        Detect blinks based on eye area changes
        """
        eyes = self.detect_eyes(frame)
        current_area = self.calculate_eye_area(eyes)
        
        # Add to history
        self.eye_areas.append(current_area)
        if len(self.eye_areas) > 10:  # Keep only last 10 frames
            self.eye_areas.pop(0)
        
        # Need at least 3 frames for comparison
        if len(self.eye_areas) < 3:
            return None
        
        # Calculate average eye area
        avg_area = sum(self.eye_areas) / len(self.eye_areas)
        
        # Check if eyes are significantly smaller (blink)
        if current_area < avg_area * (1 - self.blink_threshold) and current_area > self.min_eye_area:
            if not self.is_blinking:
                self.is_blinking = True
                self.blink_start_time = time.time()
            return None
        
        # Check if blink ended
        if self.is_blinking and current_area >= avg_area * (1 - self.blink_threshold):
            self.is_blinking = False
            blink_duration = time.time() - self.blink_start_time
            
            if blink_duration >= self.short_blink_duration:
                self.total_blinks += 1
                self.last_blink_time = time.time()
                
                if blink_duration >= self.long_blink_duration:
                    return 'long'  # Dash
                else:
                    return 'short'  # Dot
        
        return None
    
    def draw_eye_rectangles(self, frame, eyes):
        """
        Draw rectangles around detected eyes
        """
        for (x, y, w, h) in eyes:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        return frame
    
    def get_eye_area_info(self, frame):
        """
        Get current eye area information
        """
        eyes = self.detect_eyes(frame)
        area = self.calculate_eye_area(eyes)
        avg_area = sum(self.eye_areas) / len(self.eye_areas) if self.eye_areas else 0
        
        return {
            'current_area': area,
            'average_area': avg_area,
            'eye_count': len(eyes),
            'is_blinking': self.is_blinking
        }
