"""
Morse Code Conversion Module
Handles conversion between text and Morse code
"""

class MorseConverter:
    def __init__(self):
        # Morse code dictionary
        self.morse_dict = {
            'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
            'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
            'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
            'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
            'Y': '-.--', 'Z': '--..',
            '0': '-----', '1': '.----', '2': '..---', '3': '...--', '4': '....-',
            '5': '.....', '6': '-....', '7': '--...', '8': '---..', '9': '----.',
            '.': '.-.-.-', ',': '--..--', '?': '..--..', "'": '.----.', '!': '-.-.--',
            '/': '-..-.', '(': '-.--.', ')': '-.--.-', '&': '.-...', ':': '---...',
            ';': '-.-.-.', '=': '-...-', '+': '.-.-.', '-': '-....-', '_': '..--.-',
            '"': '.-..-.', '$': '...-..-', '@': '.--.-.', ' ': ' '
        }
        
        # Reverse dictionary for decoding
        self.reverse_morse = {v: k for k, v in self.morse_dict.items()}
        
        # Timing constants (in seconds)
        self.dot_duration = 0.1
        self.dash_duration = 0.3
        self.letter_pause = 0.3
        self.word_pause = 0.7
        
    def text_to_morse(self, text):
        """
        Convert text to Morse code
        """
        morse_code = []
        for char in text.upper():
            if char in self.morse_dict:
                morse_code.append(self.morse_dict[char])
            else:
                morse_code.append('?')  # Unknown character
        return ' '.join(morse_code)
    
    def morse_to_text(self, morse_code):
        """
        Convert Morse code to text
        """
        words = morse_code.split('   ')  # Split by word pause (3 spaces)
        text = []
        
        for word in words:
            letters = word.split(' ')  # Split by letter pause (1 space)
            word_text = []
            
            for letter in letters:
                if letter in self.reverse_morse:
                    word_text.append(self.reverse_morse[letter])
                else:
                    word_text.append('?')  # Unknown Morse code
            
            text.append(''.join(word_text))
        
        return ' '.join(text)
    
    def blink_sequence_to_morse(self, blink_sequence):
        """
        Convert a sequence of blinks to Morse code
        blink_sequence: list of 'short' and 'long' blinks
        """
        morse_code = []
        current_letter = []
        
        for i, blink in enumerate(blink_sequence):
            if blink == 'short':
                current_letter.append('.')
            elif blink == 'long':
                current_letter.append('-')
            elif blink == 'pause':
                if current_letter:
                    morse_code.append(''.join(current_letter))
                    current_letter = []
                else:
                    morse_code.append(' ')  # Word pause
        
        # Add the last letter if exists
        if current_letter:
            morse_code.append(''.join(current_letter))
        
        return ' '.join(morse_code)
    
    def validate_morse_code(self, morse_code):
        """
        Validate if the Morse code is properly formatted
        """
        valid_chars = set('.- ')
        return all(char in valid_chars for char in morse_code)
    
    def get_morse_examples(self):
        """
        Get some example Morse code patterns for testing
        """
        examples = {
            'HELLO': '.... . .-.. .-.. ---',
            'WORLD': '.-- --- .-. .-.. -..',
            'SOS': '... --- ...',
            'TEST': '- . ... -',
            'AES': '.- . ...'
        }
        return examples
