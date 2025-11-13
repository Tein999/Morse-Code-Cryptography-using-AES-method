"""
Test script for Morse Code Cryptography components
Tests individual modules without requiring webcam
"""

from morse_converter import MorseConverter
from aes_crypto import AESCrypto

def test_morse_converter():
    """
    Test Morse code conversion functionality
    """
    print("Testing Morse Code Converter...")
    print("=" * 40)
    
    converter = MorseConverter()
    
    # Test text to Morse
    test_text = "HELLO WORLD"
    morse_code = converter.text_to_morse(test_text)
    print(f"Text: {test_text}")
    print(f"Morse: {morse_code}")
    
    # Test Morse to text
    decrypted_text = converter.morse_to_text(morse_code)
    print(f"Decrypted: {decrypted_text}")
    
    # Test blink sequence to Morse
    blink_sequence = ['short', 'short', 'short', 'short', 'pause',  # H
                     'short', 'pause',  # E
                     'short', 'long', 'short', 'short', 'pause',  # L
                     'short', 'long', 'short', 'short', 'pause',  # L
                     'long', 'long', 'long', 'pause',  # O
                     'pause',  # Word space
                     'short', 'long', 'long', 'long', 'pause',  # W
                     'long', 'long', 'long', 'pause',  # O
                     'short', 'long', 'short', 'short', 'pause',  # R
                     'short', 'long', 'short', 'short', 'pause',  # L
                     'long', 'short', 'short', 'short', 'short']  # D
    
    morse_from_blinks = converter.blink_sequence_to_morse(blink_sequence)
    print(f"Blink sequence Morse: {morse_from_blinks}")
    
    # Test examples
    examples = converter.get_morse_examples()
    print("\nMorse Code Examples:")
    for text, morse in examples.items():
        print(f"{text}: {morse}")
    
    print("Morse converter test completed!\n")

def test_aes_crypto():
    """
    Test AES encryption functionality
    """
    print("Testing AES Crypto...")
    print("=" * 40)
    
    # Test with generated key
    crypto = AESCrypto(key_size=256)
    crypto.generate_key()
    crypto.generate_iv()
    
    test_message = "HELLO WORLD"
    print(f"Original message: {test_message}")
    
    # Encrypt
    encrypted = crypto.encrypt(test_message)
    print(f"Encrypted: {encrypted[:50]}...")
    
    # Decrypt
    decrypted = crypto.decrypt(encrypted)
    print(f"Decrypted: {decrypted}")
    
    # Test with password
    print("\nTesting password-based encryption...")
    password = "my_secret_password"
    encrypted_with_password, salt = crypto.encrypt_morse_code(test_message, password)
    print(f"Encrypted with password: {encrypted_with_password[:50]}...")
    
    decrypted_with_password = crypto.decrypt_morse_code(encrypted_with_password, password, salt)
    print(f"Decrypted with password: {decrypted_with_password}")
    
    # Test key info
    key_info = crypto.get_key_info()
    print(f"\nKey info: {key_info}")
    
    print("AES crypto test completed!\n")

def test_integration():
    """
    Test integration of Morse converter and AES crypto
    """
    print("Testing Integration...")
    print("=" * 40)
    
    converter = MorseConverter()
    crypto = AESCrypto(key_size=256)
    
    # Generate key
    crypto.generate_key()
    crypto.generate_iv()
    
    # Test message
    original_text = "SOS"
    print(f"Original text: {original_text}")
    
    # Convert to Morse
    morse_code = converter.text_to_morse(original_text)
    print(f"Morse code: {morse_code}")
    
    # Encrypt Morse code
    encrypted_morse = crypto.encrypt(morse_code)
    print(f"Encrypted Morse: {encrypted_morse[:50]}...")
    
    # Decrypt Morse code
    decrypted_morse = crypto.decrypt(encrypted_morse)
    print(f"Decrypted Morse: {decrypted_morse}")
    
    # Convert back to text
    final_text = converter.morse_to_text(decrypted_morse)
    print(f"Final text: {final_text}")
    
    # Verify
    if original_text == final_text:
        print("✅ Integration test PASSED!")
    else:
        print("❌ Integration test FAILED!")
    
    print("Integration test completed!\n")

def main():
    """
    Run all tests
    """
    print("Morse Code Cryptography - Component Tests")
    print("=" * 50)
    print()
    
    try:
        test_morse_converter()
        test_aes_crypto()
        test_integration()
        
        print("All tests completed successfully!")
        print("\nTo run the full application with webcam:")
        print("python main.py")
        
    except Exception as e:
        print(f"Test failed with error: {e}")
        print("Please check your installation and try again.")

if __name__ == "__main__":
    main()
