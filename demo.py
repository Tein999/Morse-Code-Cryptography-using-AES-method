"""
Demo script for Morse Code Cryptography
Shows how to use the components without webcam
"""

from morse_converter import MorseConverter
from aes_crypto import AESCrypto
import time

def demo_morse_conversion():
    """
    Demonstrate Morse code conversion
    """
    print("Morse Code Conversion Demo")
    print("=" * 40)
    
    converter = MorseConverter()
    
    # Demo text
    messages = ["HELLO", "WORLD", "SOS", "AES", "CRYPTO"]
    
    for message in messages:
        morse = converter.text_to_morse(message)
        decoded = converter.morse_to_text(morse)
        print(f"'{message}' -> '{morse}' -> '{decoded}'")
    
    print()

def demo_blink_simulation():
    """
    Simulate blink patterns and convert to Morse
    """
    print("Blink Pattern Simulation Demo")
    print("=" * 40)
    
    converter = MorseConverter()
    
    # Simulate blink patterns for "HELLO"
    # H: .... (4 short blinks)
    # E: . (1 short blink)  
    # L: .-.. (1 short, 1 long, 2 short)
    # L: .-.. (1 short, 1 long, 2 short)
    # O: --- (3 long blinks)
    
    blink_patterns = {
        "H": ['short', 'short', 'short', 'short', 'pause'],
        "E": ['short', 'pause'],
        "L": ['short', 'long', 'short', 'short', 'pause'],
        "O": ['long', 'long', 'long', 'pause']
    }
    
    print("Simulating blink patterns:")
    for letter, pattern in blink_patterns.items():
        morse = converter.blink_sequence_to_morse(pattern)
        print(f"Letter '{letter}': {pattern} -> '{morse}'")
    
    # Full word simulation
    full_pattern = []
    for pattern in blink_patterns.values():
        full_pattern.extend(pattern)
    
    full_morse = converter.blink_sequence_to_morse(full_pattern)
    full_text = converter.morse_to_text(full_morse)
    
    print(f"\nFull word: {full_pattern}")
    print(f"Morse code: {full_morse}")
    print(f"Decoded text: {full_text}")
    print()

def demo_encryption():
    """
    Demonstrate AES encryption
    """
    print("AES Encryption Demo")
    print("=" * 40)
    
    crypto = AESCrypto(key_size=256)
    
    # Generate key and IV
    crypto.generate_key()
    crypto.generate_iv()
    
    # Test messages
    messages = ["HELLO", "SECRET MESSAGE", "MORSE CODE"]
    
    for message in messages:
        print(f"Original: {message}")
        
        # Convert to Morse
        morse = MorseConverter().text_to_morse(message)
        print(f"Morse: {morse}")
        
        # Encrypt
        encrypted = crypto.encrypt(morse)
        print(f"Encrypted: {encrypted[:50]}...")
        
        # Decrypt
        decrypted_morse = crypto.decrypt(encrypted)
        decrypted_text = MorseConverter().morse_to_text(decrypted_morse)
        print(f"Decrypted: {decrypted_text}")
        print()

def demo_password_encryption():
    """
    Demonstrate password-based encryption
    """
    print("Password-Based Encryption Demo")
    print("=" * 40)
    
    crypto = AESCrypto(key_size=256)
    converter = MorseConverter()
    
    message = "TOP SECRET"
    password = "my_secure_password"
    
    print(f"Message: {message}")
    
    # Convert to Morse
    morse = converter.text_to_morse(message)
    print(f"Morse: {morse}")
    
    # Encrypt with password
    encrypted, salt = crypto.encrypt_morse_code(morse, password)
    print(f"Encrypted with password: {encrypted[:50]}...")
    print(f"Salt: {salt.hex()}")
    
    # Decrypt with password
    decrypted_morse = crypto.decrypt_morse_code(encrypted, password, salt)
    decrypted_text = converter.morse_to_text(decrypted_morse)
    print(f"Decrypted: {decrypted_text}")
    print()

def demo_complete_workflow():
    """
    Demonstrate the complete workflow
    """
    print("Complete Workflow Demo")
    print("=" * 40)
    
    converter = MorseConverter()
    crypto = AESCrypto(key_size=256)
    
    # Step 1: Original message
    original_message = "HELP"
    print(f"1. Original message: {original_message}")
    
    # Step 2: Convert to Morse code
    morse_code = converter.text_to_morse(original_message)
    print(f"2. Morse code: {morse_code}")
    
    # Step 3: Simulate blink pattern
    blink_pattern = []
    for char in morse_code:
        if char == '.':
            blink_pattern.append('short')
        elif char == '-':
            blink_pattern.append('long')
        elif char == ' ':
            blink_pattern.append('pause')
    
    print(f"3. Blink pattern: {blink_pattern}")
    
    # Step 4: Encrypt Morse code
    crypto.generate_key()
    crypto.generate_iv()
    encrypted_morse = crypto.encrypt(morse_code)
    print(f"4. Encrypted Morse: {encrypted_morse[:50]}...")
    
    # Step 5: Decrypt Morse code
    decrypted_morse = crypto.decrypt(encrypted_morse)
    print(f"5. Decrypted Morse: {decrypted_morse}")
    
    # Step 6: Convert back to text
    final_message = converter.morse_to_text(decrypted_morse)
    print(f"6. Final message: {final_message}")
    
    # Verification
    if original_message == final_message:
        print("OK Complete workflow successful!")
    else:
        print("FAIL Workflow failed!")
    
    print()

def main():
    """
    Run all demos
    """
    print("Morse Code Cryptography Demo")
    print("=" * 50)
    print()
    
    try:
        demo_morse_conversion()
        demo_blink_simulation()
        demo_encryption()
        demo_password_encryption()
        demo_complete_workflow()
        
        print("All demos completed successfully!")
        print("\nTo run the full application with webcam:")
        print("python main.py")
        print("\nTo run component tests:")
        print("python test_components.py")
        
    except Exception as e:
        print(f"Demo failed with error: {e}")
        print("Please check your installation and try again.")

if __name__ == "__main__":
    main()
