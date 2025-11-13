"""
Configuration file for Morse Code Cryptography App
"""

# Eye Blink Detection Settings
BLINK_DETECTION = {
    'EAR_THRESHOLD': 0.25,           # Eye closure threshold
    'EAR_CONSEC_FRAMES': 3,          # Frames for blink detection
    'LONG_BLINK_FRAMES': 8,          # Frames for long blink
    'SHORT_BLINK_DURATION': 0.3,     # Seconds for short blink
    'LONG_BLINK_DURATION': 0.8,      # Seconds for long blink
    'PAUSE_THRESHOLD': 2.0,          # Seconds for pause detection
}

# Morse Code Settings
MORSE_CODE = {
    'DOT_DURATION': 0.1,             # Duration of a dot
    'DASH_DURATION': 0.3,            # Duration of a dash
    'LETTER_PAUSE': 0.3,             # Pause between letters
    'WORD_PAUSE': 0.7,               # Pause between words
}

# AES Encryption Settings
AES_CRYPTO = {
    'KEY_SIZE': 256,                 # Key size in bits (128, 192, 256)
    'PBKDF2_ITERATIONS': 100000,     # PBKDF2 iterations for password derivation
    'SALT_LENGTH': 16,               # Salt length in bytes
}

# UI Settings
UI = {
    'WINDOW_TITLE': 'Morse Code Cryptography',
    'HELP_DISPLAY_TIME': 5.0,        # Seconds to show help
    'RECORDING_INDICATOR_SIZE': 10,  # Size of recording indicator circle
    'TEXT_FONT_SCALE': 0.6,          # Font scale for text display
    'TEXT_THICKNESS': 2,             # Text thickness
}

# Camera Settings
CAMERA = {
    'CAMERA_INDEX': 0,               # Camera index (0, 1, 2, etc.)
    'FRAME_WIDTH': 640,              # Frame width
    'FRAME_HEIGHT': 480,             # Frame height
    'FPS': 30,                       # Frames per second
}

# File Paths
PATHS = {
    'SHAPE_PREDICTOR': 'shape_predictor_68_face_landmarks.dat',
    'LOG_FILE': 'morse_crypto.log',
    'CONFIG_FILE': 'config.py',
}

# Colors (BGR format for OpenCV)
COLORS = {
    'GREEN': (0, 255, 0),
    'RED': (0, 0, 255),
    'BLUE': (255, 0, 0),
    'YELLOW': (0, 255, 255),
    'CYAN': (255, 255, 0),
    'MAGENTA': (255, 0, 255),
    'WHITE': (255, 255, 255),
    'BLACK': (0, 0, 0),
}

# Key Bindings
KEYS = {
    'QUIT': ord('q'),
    'HELP': ord('h'),
    'RECORD': ord('r'),
    'ENCRYPT': ord('e'),
    'DECRYPT': ord('d'),
    'CLEAR': ord('c'),
}

# Debug Settings
DEBUG = {
    'ENABLED': False,                # Enable debug mode
    'SAVE_FRAMES': False,            # Save frames for debugging
    'LOG_LEVEL': 'INFO',             # Log level (DEBUG, INFO, WARNING, ERROR)
    'VERBOSE_OUTPUT': False,         # Verbose console output
}
