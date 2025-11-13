"""
Morse Code Cryptography using AES Methodology
Main application integrating eye blink detection, Morse code conversion, and AES encryption
"""

import cv2
import time
import threading
from collections import deque
from eye_blink_detector import EyeBlinkDetector
from morse_converter import MorseConverter
from aes_crypto import AESCrypto

class MorseCryptoApp:
    def __init__(self):
        self.blink_detector = EyeBlinkDetector()
        self.morse_converter = MorseConverter()
        self.aes_crypto = AESCrypto(key_size=256)
        
        # Blink sequence storage
        self.blink_sequence = deque(maxlen=100)  # Store last 100 blinks
        self.current_morse = ""
        self.decrypted_text = ""
        self.encrypted_data = None
        
        # UI state
        self.running = False
        self.recording = False
        self.show_help = True
        
        # Timing for pause detection
        self.last_blink_time = 0
        self.pause_threshold = 2.0  # seconds
        
        # Create tuning window and sliders
        cv2.namedWindow('Controls', cv2.WINDOW_NORMAL)
        cv2.resizeWindow('Controls', 400, 200)
        cv2.createTrackbar('EAR_THRESH x1000', 'Controls', int(self.blink_detector.EAR_THRESHOLD*1000), 500, lambda v: None)
        cv2.createTrackbar('SHORT ms', 'Controls', int(self.blink_detector.short_blink_duration*1000), 1500, lambda v: None)
        cv2.createTrackbar('LONG ms', 'Controls', int(self.blink_detector.long_blink_duration*1000), 3000, lambda v: None)

        # UI toggles
        self.show_chart = False
        self.chart_scale = 100  # percent
        cv2.createTrackbar('Chart %', 'Controls', self.chart_scale, 200, lambda v: None)
        
    def start_camera(self):
        """
        Start the webcam and begin eye blink detection
        """
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("Error: Could not open webcam")
            return
        
        print("Starting Morse Code Cryptography App...")
        print("Press 'h' for help, 'r' to start/stop recording, 'e' to encrypt, 'd' to decrypt, 'q' to quit")
        
        self.running = True
        
        while self.running:
            ret, frame = cap.read()
            if not ret:
                break
            
            # Flip frame horizontally for mirror effect
            frame = cv2.flip(frame, 1)
            
            # Detect blinks
            blink_type = self.blink_detector.detect_blink(frame)
            
            if blink_type and self.recording:
                self.blink_sequence.append(blink_type)
                self.last_blink_time = time.time()
                print(f"Blink detected: {blink_type}")
            
            # Check for pause in recording
            if self.recording and time.time() - self.last_blink_time > self.pause_threshold and self.blink_sequence:
                self.blink_sequence.append('pause')
                self.last_blink_time = time.time()
            
            # Get current EAR value for display
            ear_value = self.blink_detector.get_ear_value(frame)
            
            # Draw UI
            self.draw_ui(frame, ear_value, blink_type)

            # Overlay landmarks
            frame = self.blink_detector.draw_last_landmarks(frame)
            
            # Show the frame
            cv2.imshow('Morse Code Cryptography', frame)

            # Read sliders and update thresholds
            ear_tr = cv2.getTrackbarPos('EAR_THRESH x1000', 'Controls') / 1000.0
            short_ms = cv2.getTrackbarPos('SHORT ms', 'Controls')
            long_ms = cv2.getTrackbarPos('LONG ms', 'Controls')
            self.chart_scale = max(50, cv2.getTrackbarPos('Chart %', 'Controls'))
            self.blink_detector.EAR_THRESHOLD = max(0.05, min(0.45, ear_tr))
            self.blink_detector.short_blink_duration = max(100, short_ms) / 1000.0
            self.blink_detector.long_blink_duration = max(self.blink_detector.short_blink_duration*2, long_ms/1000.0)

            # Re-render chart if visible (to apply scale changes)
            if self.show_chart:
                self.render_morse_chart()

            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('h'):
                self.show_help = not self.show_help
            elif key == ord('r'):
                self.toggle_recording()
            elif key == ord('e'):
                self.encrypt_sequence()
            elif key == ord('d'):
                self.decrypt_sequence()
            elif key == ord('c'):
                self.clear_sequence()
            elif key == ord('m'):
                self.toggle_morse_chart()
        
        cap.release()
        cv2.destroyAllWindows()

    def toggle_morse_chart(self):
        """
        Toggle a separate window showing a Morse reference chart
        """
        self.show_chart = not self.show_chart
        if not self.show_chart:
            try:
                cv2.destroyWindow('Morse Chart')
            except Exception:
                pass
        else:
            self.render_morse_chart()

    def render_morse_chart(self):
        """
        Render the Morse chart window based on current mapping
        """
        import numpy as np
        s = max(0.5, min(2.0, self.chart_scale / 100.0))
        width = int(1000 * s)
        height = int(900 * s)
        chart = np.full((height, width, 3), (10, 10, 10), dtype=np.uint8)
        cv2.namedWindow('Morse Chart', cv2.WINDOW_NORMAL)
        cv2.resizeWindow('Morse Chart', width, height)
        cv2.putText(chart, 'Morse Reference (A-Z, 0-9)  -  press M to close', (int(20*s), int(40*s)), cv2.FONT_HERSHEY_SIMPLEX, 0.9*s, (255, 255, 255), int(2*s))
        items = [(k, v) for k, v in self.morse_converter.morse_dict.items() if k != ' ']
        items.sort(key=lambda x: x[0])
        cols = 3
        rows = int(np.ceil(len(items)/cols))
        cell_w, cell_h = int(300*s), int(60*s)
        start_x, start_y = int(20*s), int(80*s)
        for idx, (char, code) in enumerate(items):
            r = idx // cols
            c = idx % cols
            x = start_x + c * (cell_w + int(12*s))
            y = start_y + r * (cell_h + int(12*s))
            cv2.rectangle(chart, (x, y), (x + cell_w, y + cell_h), (60, 60, 60), int(2*s))
            cv2.putText(chart, f"{char}", (x + int(14*s), y + int(38*s)), cv2.FONT_HERSHEY_SIMPLEX, 0.9*s, (255, 255, 255), int(2*s))
            cv2.putText(chart, code, (x + int(60*s), y + int(38*s)), cv2.FONT_HERSHEY_SIMPLEX, 0.9*s, (0, 255, 255), int(2*s))
        cv2.imshow('Morse Chart', chart)
    
    def draw_ui(self, frame, ear_value, current_blink):
        """
        Draw the user interface on the frame
        """
        height, width = frame.shape[:2]
        
        # Draw background rectangles for text
        cv2.rectangle(frame, (10, 10), (width - 10, 120), (0, 0, 0), -1)
        cv2.rectangle(frame, (10, 10), (width - 10, 120), (255, 255, 255), 2)
        
        # Status text
        status = "RECORDING" if self.recording else "STANDBY"
        color = (0, 255, 0) if self.recording else (0, 0, 255)
        cv2.putText(frame, f"Status: {status}", (20, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
        
        # EAR value
        cv2.putText(frame, f"EAR: {ear_value:.3f}", (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # Blink count
        cv2.putText(frame, f"Blinks: {self.blink_detector.total_blinks}", (20, 85), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # Current blink type
        if current_blink:
            cv2.putText(frame, f"Current: {current_blink.upper()}", (width - 200, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
        
        # Morse code display
        if self.current_morse:
            cv2.putText(frame, f"Morse: {self.current_morse}", (20, 110), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)
        
        # Decrypted text display
        if self.decrypted_text:
            cv2.putText(frame, f"Text: {self.decrypted_text}", (20, 130), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        
        # Help text
        if self.show_help:
            help_y = height - 150
            cv2.rectangle(frame, (10, help_y), (width - 10, height - 10), (0, 0, 0), -1)
            cv2.rectangle(frame, (10, help_y), (width - 10, height - 10), (255, 255, 255), 2)
            
            help_text = [
                "Controls:",
                "H - Toggle help",
                "R - Start/Stop recording",
                "E - Encrypt sequence",
                "D - Decrypt sequence", 
                "C - Clear sequence",
                "Q - Quit"
            ]
            
            for i, text in enumerate(help_text):
                cv2.putText(frame, text, (20, help_y + 20 + i * 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Recording indicator
        if self.recording:
            cv2.circle(frame, (width - 30, 30), 10, (0, 0, 255), -1)
    
    def toggle_recording(self):
        """
        Toggle recording state
        """
        self.recording = not self.recording
        if self.recording:
            print("Started recording blinks...")
            self.blink_sequence.clear()
        else:
            print("Stopped recording blinks...")
    
    def encrypt_sequence(self):
        """
        Convert blink sequence to Morse code and encrypt it
        """
        # Prefer the currently built Morse if present; otherwise build from sequence
        if not self.current_morse:
            if not self.blink_sequence:
                print("No blink sequence to encrypt!")
                return
            self.current_morse = self.morse_converter.blink_sequence_to_morse(list(self.blink_sequence))
        
        print(f"Morse code: {self.current_morse}")
        
        # Ensure key/iv exist for same-session decrypt
        if self.aes_crypto.key is None:
            self.aes_crypto.generate_key()
        if self.aes_crypto.iv is None:
            self.aes_crypto.generate_iv()
        
        try:
            self.encrypted_data = self.aes_crypto.encrypt(self.current_morse)
            print(f"Encrypted data: {self.encrypted_data[:60]}...")
            print("Encryption successful!")
        except Exception as e:
            print(f"Encryption failed: {e}")
    
    def decrypt_sequence(self):
        """
        Decrypt and convert back to text
        """
        if not self.encrypted_data:
            print("No encrypted data available! Press 'e' to encrypt first.")
            return
        
        try:
            decrypted_morse = self.aes_crypto.decrypt(self.encrypted_data)
            self.decrypted_text = self.morse_converter.morse_to_text(decrypted_morse)
            print(f"Decrypted Morse: {decrypted_morse}")
            print(f"Decrypted text: {self.decrypted_text}")
        except Exception as e:
            print(f"Decryption failed: {e}")
    
    def clear_sequence(self):
        """
        Clear the current blink sequence and reset
        """
        self.blink_sequence.clear()
        self.current_morse = ""
        self.decrypted_text = ""
        print("Sequence cleared!")

def main():
    """
    Main function to run the application
    """
    print("Morse Code Cryptography using AES Methodology")
    print("=" * 50)
    
    # Check if required files exist
    import os
    if not os.path.exists("shape_predictor_68_face_landmarks.dat"):
        print("Error: shape_predictor_68_face_landmarks.dat not found!")
        print("Please download it from: http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2")
        print("Extract it and place it in the project directory.")
        return
    
    # Create and run the app
    app = MorseCryptoApp()
    app.start_camera()

if __name__ == "__main__":
    main()
