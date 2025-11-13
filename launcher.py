"""
Launcher script for Morse Code Cryptography App
Helps users choose between basic and advanced versions
"""

import os
import sys
import subprocess

def check_dlib_installation():
    """
    Check if dlib is properly installed
    """
    try:
        import dlib
        return True
    except ImportError:
        return False

def check_shape_predictor():
    """
    Check if shape predictor file exists
    """
    return os.path.exists("shape_predictor_68_face_landmarks.dat")

def check_basic_requirements():
    """
    Check if basic requirements are installed
    """
    try:
        import cv2
        import numpy
        from Crypto.Cipher import AES
        return True
    except ImportError:
        return False

def install_basic_requirements():
    """
    Install basic requirements
    """
    print("Installing basic requirements...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements_basic.txt"])
        return True
    except subprocess.CalledProcessError:
        return False

def download_shape_predictor():
    """
    Download shape predictor file
    """
    print("Downloading shape predictor...")
    try:
        subprocess.check_call([sys.executable, "setup.py"])
        return True
    except subprocess.CalledProcessError:
        return False

def run_basic_version():
    """
    Run the basic version of the app
    """
    print("Starting basic version...")
    try:
        subprocess.run([sys.executable, "main_simple.py"])
    except KeyboardInterrupt:
        print("\nApplication stopped by user.")
    except Exception as e:
        print(f"Error running basic version: {e}")

def run_advanced_version():
    """
    Run the advanced version of the app
    """
    print("Starting advanced version...")
    try:
        subprocess.run([sys.executable, "main.py"])
    except KeyboardInterrupt:
        print("\nApplication stopped by user.")
    except Exception as e:
        print(f"Error running advanced version: {e}")

def run_demo():
    """
    Run the demo
    """
    print("Running demo...")
    try:
        subprocess.run([sys.executable, "demo.py"])
    except KeyboardInterrupt:
        print("\nDemo stopped by user.")
    except Exception as e:
        print(f"Error running demo: {e}")

def run_tests():
    """
    Run component tests
    """
    print("Running tests...")
    try:
        subprocess.run([sys.executable, "test_components.py"])
    except KeyboardInterrupt:
        print("\nTests stopped by user.")
    except Exception as e:
        print(f"Error running tests: {e}")

def main():
    """
    Main launcher function
    """
    print("Morse Code Cryptography App Launcher")
    print("=" * 50)
    print()
    
    # Check system status
    dlib_installed = check_dlib_installation()
    shape_predictor_exists = check_shape_predictor()
    basic_requirements_installed = check_basic_requirements()
    
    print("System Status:")
    print(f"  Basic requirements: {'OK' if basic_requirements_installed else 'FAIL'}")
    print(f"  dlib installed: {'OK' if dlib_installed else 'FAIL'}")
    print(f"  Shape predictor: {'OK' if shape_predictor_exists else 'FAIL'}")
    print()
    
    # If basic requirements are not installed, install them
    if not basic_requirements_installed:
        print("Installing basic requirements...")
        if install_basic_requirements():
            print("OK Basic requirements installed successfully!")
        else:
            print("FAIL Failed to install basic requirements.")
            print("Please install manually: pip install -r requirements_basic.txt")
            return
        print()
    
    while True:
        print("Choose an option:")
        print("1. Run Demo (no webcam required)")
        print("2. Run Basic Version (OpenCV only)")
        
        if dlib_installed and shape_predictor_exists:
            print("3. Run Advanced Version (with dlib)")
        else:
            print("3. Run Advanced Version (with dlib) - Not available")
        
        print("4. Run Tests")
        print("5. Install Advanced Requirements")
        print("6. Exit")
        print()
        
        try:
            choice = input("Enter your choice (1-6): ").strip()
            
            if choice == "1":
                run_demo()
            elif choice == "2":
                run_basic_version()
            elif choice == "3":
                if dlib_installed and shape_predictor_exists:
                    run_advanced_version()
                else:
                    print("FAIL Advanced version not available.")
                    print("dlib installed:", dlib_installed)
                    print("Shape predictor exists:", shape_predictor_exists)
                    print("Please install advanced requirements first (option 5).")
            elif choice == "4":
                run_tests()
            elif choice == "5":
                print("Installing advanced requirements...")
                if install_basic_requirements() and download_shape_predictor():
                    print("OK Advanced requirements installed successfully!")
                    print("You can now use the advanced version.")
                else:
                    print("FAIL Failed to install advanced requirements.")
                    print("Please check the installation guide.")
            elif choice == "6":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter 1-6.")
            
            print()
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
