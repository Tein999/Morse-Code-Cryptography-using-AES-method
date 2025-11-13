# Installation Guide for Morse Code Cryptography App

This guide provides detailed installation instructions for both the basic version (without dlib) and the advanced version (with dlib) of the Morse Code Cryptography application.

## Quick Start (Basic Version)

The basic version works without dlib and uses OpenCV's built-in eye detection. This is the easiest way to get started.

### 1. Install Basic Requirements

```bash
pip install -r requirements_basic.txt
```

### 2. Run the Application

```bash
python main_simple.py
```

## Advanced Version (with dlib)

The advanced version provides more accurate eye blink detection using dlib's facial landmark detection.

### Prerequisites

#### Windows

1. **Install Visual Studio Build Tools**:
   - Download Visual Studio Build Tools from: https://visualstudio.microsoft.com/visual-cpp-build-tools/
   - Install with "C++ build tools" workload
   - This is required to compile dlib from source

2. **Install CMake** (if not already installed):
   - Download from: https://cmake.org/download/
   - Add CMake to your PATH

#### Linux (Ubuntu/Debian)

```bash
sudo apt-get update
sudo apt-get install build-essential cmake
sudo apt-get install libopenblas-dev liblapack-dev
sudo apt-get install libx11-dev libgtk-3-dev
sudo apt-get install libavcodec-dev libavformat-dev libswscale-dev
```

#### macOS

```bash
# Install Xcode command line tools
xcode-select --install

# Install dependencies using Homebrew
brew install cmake
brew install openblas
```

### Installation Steps

1. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Download dlib shape predictor**:
   ```bash
   python setup.py
   ```
   
   Or manually:
   - Download: http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2
   - Extract the .bz2 file
   - Place `shape_predictor_68_face_landmarks.dat` in the project directory

3. **Run the advanced application**:
   ```bash
   python main.py
   ```

## Troubleshooting

### Common Issues

#### 1. dlib Installation Fails on Windows

**Error**: "You must use Visual Studio to build a python extension on windows"

**Solution**: Install Visual Studio Build Tools as described in the prerequisites section.

#### 2. CMake Not Found

**Error**: "CMake Error: Could not find cmake"

**Solution**: Install CMake and add it to your PATH.

#### 3. Webcam Not Detected

**Error**: "Could not open webcam"

**Solutions**:
- Ensure your webcam is connected and not being used by another application
- Try changing the camera index in the code (0, 1, 2, etc.)
- Check if your webcam drivers are installed

#### 4. Poor Blink Detection

**Solutions**:
- Ensure good lighting conditions
- Position your face clearly in the camera view
- Adjust detection parameters in the configuration
- Use the advanced version with dlib for better accuracy

#### 5. Import Errors

**Error**: "ModuleNotFoundError: No module named 'Crypto'"

**Solution**: Install the required packages:
```bash
pip install -r requirements_basic.txt
```

### Performance Optimization

#### For Better Performance

1. **Use a good webcam**: Higher resolution and frame rate improve detection
2. **Good lighting**: Ensure your face is well-lit
3. **Stable position**: Keep your head relatively still
4. **Adjust parameters**: Modify detection thresholds in the configuration

#### For Lower-End Systems

1. **Use the basic version**: `main_simple.py` requires fewer resources
2. **Reduce frame rate**: Modify the camera FPS setting
3. **Lower resolution**: Reduce camera resolution in the code

## Testing Your Installation

### 1. Run the Demo

```bash
python demo.py
```

This will test all components without requiring a webcam.

### 2. Run Component Tests

```bash
python test_components.py
```

This will test individual modules.

### 3. Test Webcam Detection

```bash
# Basic version
python main_simple.py

# Advanced version (if dlib is installed)
python main.py
```

## Configuration

You can customize the application by modifying `config.py`:

- **Blink Detection**: Adjust thresholds and timing
- **Morse Code**: Modify timing parameters
- **AES Encryption**: Change key size and settings
- **UI**: Customize display settings

## Alternative Installation Methods

### Using Conda

```bash
# Create a new environment
conda create -n morse-crypto python=3.8

# Activate the environment
conda activate morse-crypto

# Install packages
conda install opencv numpy
pip install pycryptodome imutils

# For dlib (if needed)
conda install -c conda-forge dlib
```

### Using Virtual Environment

```bash
# Create virtual environment
python -m venv morse-crypto-env

# Activate (Windows)
morse-crypto-env\Scripts\activate

# Activate (Linux/macOS)
source morse-crypto-env/bin/activate

# Install packages
pip install -r requirements_basic.txt
```

## System Requirements

### Minimum Requirements

- Python 3.7+
- 4GB RAM
- Webcam
- Windows 10, macOS 10.14, or Ubuntu 18.04+

### Recommended Requirements

- Python 3.8+
- 8GB RAM
- HD webcam (720p or higher)
- Good lighting conditions
- Windows 11, macOS 12+, or Ubuntu 20.04+

## Getting Help

If you encounter issues:

1. Check this installation guide
2. Run the demo to test basic functionality
3. Check the troubleshooting section
4. Ensure all prerequisites are installed
5. Try the basic version first

## Next Steps

Once installation is complete:

1. Read the main README.md for usage instructions
2. Try the demo to understand the workflow
3. Experiment with different settings
4. Customize the application for your needs
