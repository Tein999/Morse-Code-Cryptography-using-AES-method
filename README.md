# Morse Code Cryptography using AES Methodology

A Python application that enables secure communication by translating eye blinks into Morse code, which is then encrypted using AES. The system uses computer vision to capture and interpret user input, providing a hands-free and accessible communication tool.

## 🚀 Quick Start

**Easiest way to get started:**

```bash
python launcher.py
```

This will guide you through installation and let you choose between basic and advanced versions.

## 📋 Features

- **Eye Blink Detection**: Uses OpenCV (and optionally dlib) to detect eye blinks
- **Morse Code Conversion**: Translates blink patterns (short/long) into Morse code and back to text
- **AES Encryption**: Encrypts Morse code using AES-256 encryption with PyCryptodome
- **Real-time Processing**: Provides live feedback showing detected blinks, Morse code, and decrypted text
- **Modular Design**: Clean separation between computer vision, Morse code conversion, and encryption modules
- **Two Versions**: Basic (OpenCV only) and Advanced (with dlib for better accuracy)

## 🎯 Two Versions Available

### Basic Version (Recommended for beginners)
- Uses OpenCV's built-in eye detection
- No additional dependencies required
- Works on all systems
- Run with: `python main_simple.py`

### Advanced Version (For better accuracy)
- Uses dlib for facial landmark detection
- More accurate blink detection
- Requires Visual Studio Build Tools on Windows
- Run with: `python main.py`

## 📦 Requirements

- Python 3.7+
- Webcam
- Windows/Linux/macOS

## 🛠️ Installation

### Option 1: Use the Launcher (Recommended)

```bash
python launcher.py
```

### Option 2: Manual Installation

#### Basic Version (No dlib required)

```bash
pip install -r requirements_basic.txt
python main_simple.py
```

#### Advanced Version (With dlib)

1. Install Visual Studio Build Tools (Windows only)
2. Install requirements:
```bash
pip install -r requirements.txt
python setup.py
```
3. Run the application:
```bash
python main.py
```

For detailed installation instructions, see [INSTALLATION.md](INSTALLATION.md).

## 🎮 Usage

### Using the Launcher

```bash
python launcher.py
```

### Direct Usage

#### Basic Version
```bash
python main_simple.py
```

#### Advanced Version
```bash
python main.py
```

#### Demo (No webcam required)
```bash
python demo.py
```

2. Position your face in front of the webcam
3. Use the following controls:
   - **H**: Toggle help display
   - **R**: Start/stop recording blinks
   - **E**: Encrypt the recorded blink sequence
   - **D**: Decrypt and convert to text
   - **C**: Clear the current sequence
   - **Q**: Quit the application

## How It Works

### 1. Eye Blink Detection
- Uses dlib's facial landmark detector to identify eye regions
- Calculates Eye Aspect Ratio (EAR) to determine if eyes are open or closed
- Differentiates between short blinks (dots) and long blinks (dashes) based on duration

### 2. Morse Code Conversion
- Converts blink sequences to Morse code using standard patterns
- Supports all letters, numbers, and common punctuation
- Handles spacing between letters and words

### 3. AES Encryption
- Encrypts Morse code using AES-256 encryption
- Supports password-based key derivation using PBKDF2
- Generates secure random initialization vectors

## Project Structure

```
├── main.py                 # Main application
├── eye_blink_detector.py   # Eye blink detection module
├── morse_converter.py      # Morse code conversion module
├── aes_crypto.py          # AES encryption module
├── setup.py               # Setup script
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Dependencies

- `opencv-python`: Computer vision and webcam access
- `dlib`: Facial landmark detection
- `pycryptodome`: AES encryption/decryption
- `numpy`: Numerical operations
- `imutils`: Image processing utilities
- `scipy`: Scientific computing (for distance calculations)

## Troubleshooting

### Common Issues

1. **"shape_predictor_68_face_landmarks.dat not found"**
   - Run `python setup.py` to download automatically
   - Or download manually from the dlib website

2. **Webcam not detected**
   - Ensure your webcam is connected and not being used by another application
   - Try changing the camera index in `main.py` (0, 1, 2, etc.)

3. **Poor blink detection**
   - Ensure good lighting conditions
   - Position your face clearly in the camera view
   - Adjust the EAR threshold in `eye_blink_detector.py` if needed

4. **Installation issues**
   - Make sure you have Python 3.7+ installed
   - Try using a virtual environment
   - On Windows, you may need Visual Studio Build Tools for dlib

## Customization

### Adjusting Blink Detection
Modify these parameters in `eye_blink_detector.py`:
- `EAR_THRESHOLD`: Sensitivity for eye closure detection
- `LONG_BLINK_FRAMES`: Minimum frames for a long blink
- `short_blink_duration`: Duration threshold for short blinks
- `long_blink_duration`: Duration threshold for long blinks

### Adding New Morse Code Patterns
Extend the `morse_dict` in `morse_converter.py` to add custom characters or patterns.

### Changing Encryption Settings
Modify the AES key size or encryption mode in `aes_crypto.py`.

## Security Notes

- Never hardcode encryption keys in production
- Use strong, unique passwords for key derivation
- Consider implementing key rotation for enhanced security
- Store encrypted data securely

## Future Enhancements

- Support for multiple users
- Voice output for decrypted text
- Network communication capabilities
- Advanced encryption modes
- Machine learning-based blink detection
- Mobile app integration

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## Acknowledgments

- dlib library for facial landmark detection
- OpenCV community for computer vision tools
- PyCryptodome for cryptographic functions
