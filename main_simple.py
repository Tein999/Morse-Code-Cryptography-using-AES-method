"""
Morse Code Cryptography using AES Methodology - Simple Version
Main application using basic OpenCV eye detection (no dlib required)
"""

import cv2
import time
import threading
from collections import deque
from eye_blink_detector_simple import SimpleEyeBlinkDetector
from morse_converter import MorseConverter
from aes_crypto import AESCrypto

class SimpleMorseCryptoApp:
    def __init__(self):
        self.blink_detector = SimpleEyeBlinkDetector()
        self.morse_converter = MorseConverter()
        self.aes_crypto = AESCrypto(key_size=256)
        
        # Blink sequence storage
        self.blink_sequence = deque(maxlen=100)
        self.current_morse = ""
        self.decrypted_text = ""
        
        # UI state
        self.running = False
        self.recording = False
        self.show_help = True
        
        # Timing for pause detection
        self.last_blink_time = 0
        self.pause_threshold = 2.0  # seconds
        
    def start_camera(self):
        """
        Start the webcam and begin eye blink detection
        """
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("Error: Could not open webcam")
            return
        
        print("Starting Morse Code Cryptography App (Simple Version)...")
        print("Press 'h' for help, 'r' to start/stop recording, 'e' to encrypt, 'd' to decrypt, 'q' to quit")
        
        self.running = True
        
        while self.running:
            ret, frame = cap.read()
            if not ret:
                break
            
            # Flip frame horizontally for mirror effect
            frame = cv2.flip(frame, 1)
            
            # Detect eyes and blinks
            eyes = self.blink_detector.detect_eyes(frame)
            blink_type = self.blink_detector.detect_blink(frame)
            
            # Draw eye rectangles
            frame = self.blink_detector.draw_eye_rectangles(frame, eyes)
            
            if blink_type and self.recording:
                self.blink_sequence.append(blink_type)
                self.last_blink_time = time.time()
                print(f"Blink detected: {blink_type}")
            
            # Check for pause in recording
            if self.recording and time.time() - self.last_blink_time > self.pause_threshold and self.blink_sequence:
                self.blink_sequence.append('pause')
                self.last_blink_time = time.time()
            
            # Get eye area info for display
            eye_info = self.blink_detector.get_eye_area_info(frame)
            
            # Draw UI
            self.draw_ui(frame, eye_info, blink_type)
            
            # Show the frame
            cv2.imshow('Morse Code Cryptography (Simple)', frame)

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
        
        cap.release()
        cv2.destroyAllWindows()
    
    def draw_ui(self, frame, eye_info, current_blink):
        """
        Draw the user interface on the frame
        """
        height, width = frame.shape[:2]
        
        # Draw background rectangles for text
        cv2.rectangle(frame, (10, 10), (width - 10, 140), (0, 0, 0), -1)
        cv2.rectangle(frame, (10, 10), (width - 10, 140), (255, 255, 255), 2)
        
        # Status text
        status = "RECORDING" if self.recording else "STANDBY"
        color = (0, 255, 0) if self.recording else (0, 0, 255)
        cv2.putText(frame, f"Status: {status}", (20, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
        
        # Eye detection info
        cv2.putText(frame, f"Eyes detected: {eye_info['eye_count']}", (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        cv2.putText(frame, f"Eye area: {eye_info['current_area']:.0f}", (20, 85), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # Blink count
        cv2.putText(frame, f"Blinks: {self.blink_detector.total_blinks}", (20, 110), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # Current blink type
        if current_blink:
            cv2.putText(frame, f"Current: {current_blink.upper()}", (width - 200, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
        
        # Morse code display
        if self.current_morse:
            cv2.putText(frame, f"Morse: {self.current_morse}", (20, 135), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)
        
        # Decrypted text display
        if self.decrypted_text:
            cv2.putText(frame, f"Text: {self.decrypted_text}", (20, 155), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        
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
        if not self.blink_sequence:
            print("No blink sequence to encrypt!")
            return
        
        # Convert blinks to Morse code
        morse_code = self.morse_converter.blink_sequence_to_morse(list(self.blink_sequence))
        self.current_morse = morse_code
        
        print(f"Morse code: {morse_code}")
        
        # Encrypt the Morse code
        try:
            encrypted_data = self.aes_crypto.encrypt_morse_code(morse_code)
            print(f"Encrypted data: {encrypted_data}")
            print("Encryption successful!")
        except Exception as e:
            print(f"Encryption failed: {e}")
    
    def decrypt_sequence(self):
        """
        Decrypt and convert back to text
        """
        if not self.current_morse:
            print("No Morse code to decrypt!")
            return
        
        try:
            # For demo purposes, we'll decrypt the current Morse code
            # In a real scenario, you'd have the encrypted data
            decrypted_morse = self.current_morse
            self.decrypted_text = self.morse_converter.morse_to_text(decrypted_morse)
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
    print("Morse Code Cryptography using AES Methodology (Simple Version)")
    print("=" * 70)
    print("Note: This version uses basic OpenCV eye detection.")
    print("For more accurate detection, install dlib and use main.py")
    print()
    
    # Create and run the app
    app = SimpleMorseCryptoApp()
    app.start_camera()

if __name__ == "__main__":
    main()
