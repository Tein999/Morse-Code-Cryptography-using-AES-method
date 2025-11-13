# aes_crypto.py
"""
AES Encryption/Decryption helper using PyCryptodome.

Features:
- Supports 128/192/256-bit keys
- Deterministic key derivation from a password (SHA-256 -> truncated)
- Generates random key & IV when needed and saves them to disk (aes_key.bin, aes_iv.bin)
- Encrypt returns base64(IV + ciphertext)
- Decrypt extracts IV from payload and uses provided/loaded key
"""

import os
import base64
import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

KEY_FILE = "aes_key.bin"
IV_FILE = "aes_iv.bin"

class AESCrypto:
    def __init__(self, key_size=256):
        if key_size not in (128, 192, 256):
            raise ValueError("key_size must be one of: 128, 192, 256")
        self.key_size = key_size
        self.key = None  # raw bytes
        self.iv = None   # raw bytes
        self._key_generated = False  # tracks if key was generated (so we decide whether to save it)

    # -------------------------
    # Key / IV management
    # -------------------------
    def generate_key(self):
        """Generate a random key for this session and mark it as generated."""
        self.key = get_random_bytes(self.key_size // 8)
        self._key_generated = True
        return self.key

    def generate_iv(self):
        """Generate a random IV for this session."""
        self.iv = get_random_bytes(16)
        return self.iv

    def set_key_from_password(self, password: str):
        """
        Deterministically derive a key from a password using SHA-256 and truncate to desired length.
        This is deterministic: same password -> same key.
        """
        if password is None:
            raise ValueError("password must be provided")
        digest = hashlib.sha256(password.encode("utf-8")).digest()
        self.key = digest[: self.key_size // 8 ]
        self._key_generated = False
        return self.key

    def set_key_from_hex(self, hexstr: str):
        """Set a raw key by hex string (useful if UI provides a hex key)."""
        self.key = bytes.fromhex(hexstr)
        self._key_generated = False
        return self.key

    def save_key_iv_to_disk(self):
        """Save current key and iv to disk (only if present)."""
        if self.key is not None:
            with open(KEY_FILE, "wb") as f:
                f.write(self.key)
        if self.iv is not None:
            with open(IV_FILE, "wb") as f:
                f.write(self.iv)

    def load_key_iv_from_disk(self):
        """Load key/iv from disk if files exist. Returns True if loaded."""
        loaded = False
        if os.path.exists(KEY_FILE):
            with open(KEY_FILE, "rb") as f:
                self.key = f.read()
            loaded = True
        if os.path.exists(IV_FILE):
            with open(IV_FILE, "rb") as f:
                self.iv = f.read()
            loaded = True
        return loaded

    def clear_saved_key_iv(self):
        """Remove saved key/iv files from disk (if any)."""
        try:
            if os.path.exists(KEY_FILE):
                os.remove(KEY_FILE)
            if os.path.exists(IV_FILE):
                os.remove(IV_FILE)
        except Exception:
            pass

    # -------------------------
    # Encryption / Decryption
    # -------------------------
    def encrypt(self, plaintext: str, key: bytes = None, iv: bytes = None) -> str:
        """
        Encrypt plaintext and return base64(IV + ciphertext).
        If key/iv are not provided, uses self.key/self.iv (generating them if missing).
        If the key was generated (not derived from a password), the key/iv will be saved to disk
        so you can decrypt later (even after restarting).
        """
        if key is None:
            if self.key is None:
                self.generate_key()
        else:
            self.key = key

        if iv is None:
            if self.iv is None:
                self.generate_iv()
        else:
            self.iv = iv

        if self.key is None or self.iv is None:
            raise ValueError("Key and IV must be available for encryption")

        cipher = AES.new(self.key, AES.MODE_CBC, iv=self.iv)
        padded = pad(plaintext.encode("utf-8"), AES.block_size)
        ct = cipher.encrypt(padded)

        payload = self.iv + ct
        b64 = base64.b64encode(payload).decode("utf-8")

        # If we generated the key for this session (not password-derived), save it for reuse
        if self._key_generated:
            try:
                self.save_key_iv_to_disk()
            except Exception:
                # Do not fail encryption if filesystem save fails
                pass

        return b64

    def decrypt(self, b64_payload: str, key: bytes = None) -> str:
        """
        Decrypt a base64(IV + ciphertext) payload and return plaintext string.
        If key is not supplied, attempt to use self.key; if self.key missing, attempt to load from disk.
        """
        if key is None:
            if self.key is None:
                # attempt to load saved key/iv from disk
                self.load_key_iv_from_disk()
        else:
            self.key = key

        if self.key is None:
            raise ValueError("No AES key available for decryption. Call set_key_from_password(...) or set_key_from_hex(...), or ensure aes_key.bin exists.")

        try:
            raw = base64.b64decode(b64_payload.encode("utf-8"))
        except Exception as e:
            raise ValueError("Invalid base64 ciphertext") from e

        if len(raw) < 16:
            raise ValueError("Ciphertext too short - missing IV or data")

        iv = raw[:16]
        ct = raw[16:]

        # Use IV from payload (this is correct even if a saved IV exists)
        cipher = AES.new(self.key, AES.MODE_CBC, iv=iv)
        try:
            padded = cipher.decrypt(ct)
            plaintext = unpad(padded, AES.block_size)
            return plaintext.decode("utf-8")
        except ValueError as e:
            # Wrong key, corrupted ciphertext, or padding error
            raise ValueError("Decryption failed (wrong key, corrupted ciphertext, or padding error)") from e

    # -------------------------
    # Convenience helpers for morse-specific functions (matching your earlier API)
    # -------------------------
    def encrypt_morse_code(self, morse_code: str, password: str = None):
        """
        Encrypt Morse code. If password is provided, derive key deterministically from it.
        Returns: if password was used -> (b64_ciphertext, None)
                 if random key used -> (b64_ciphertext, None) but key/iv saved to disk
        """
        if password:
            self.set_key_from_password(password)
        else:
            if self.key is None:
                self.generate_key()
        if self.iv is None:
            self.generate_iv()

        return self.encrypt(morse_code)

    def decrypt_morse_code(self, encrypted_morse: str, password: str = None):
        """
        Decrypt Morse code. If password provided, use it to derive key first.
        """
        if password:
            self.set_key_from_password(password)
        # decrypt will load saved key if necessary
        return self.decrypt(encrypted_morse)
