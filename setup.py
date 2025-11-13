"""
Setup script for Morse Code Cryptography App
"""

import os
import urllib.request
import bz2
import subprocess
import sys

def download_shape_predictor():
    """
    Download the dlib shape predictor file
    """
    url = "http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2"
    filename = "shape_predictor_68_face_landmarks.dat.bz2"
    extracted_filename = "shape_predictor_68_face_landmarks.dat"
    
    if os.path.exists(extracted_filename):
        print(f"{extracted_filename} already exists!")
        return True
    
    print(f"Downloading {filename}...")
    try:
        urllib.request.urlretrieve(url, filename)
        print("Download completed!")
        
        print(f"Extracting {filename}...")
        with bz2.BZ2File(filename, 'rb') as source_file:
            with open(extracted_filename, 'wb') as dest_file:
                dest_file.write(source_file.read())
        
        print("Extraction completed!")
        
        # Clean up the compressed file
        os.remove(filename)
        print(f"Cleaned up {filename}")
        
        return True
        
    except Exception as e:
        print(f"Error downloading shape predictor: {e}")
        return False

def install_requirements():
    """
    Install required Python packages
    """
    print("Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("Package installation completed!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error installing packages: {e}")
        return False

def main():
    """
    Main setup function
    """
    print("Setting up Morse Code Cryptography App...")
    print("=" * 50)
    
    # Install requirements
    if not install_requirements():
        print("Failed to install requirements. Please install manually.")
        return False
    
    # Download shape predictor
    if not download_shape_predictor():
        print("Failed to download shape predictor. Please download manually.")
        return False
    
    print("\nSetup completed successfully!")
    print("You can now run the application with: python main.py")
    return True

if __name__ == "__main__":
    main()
