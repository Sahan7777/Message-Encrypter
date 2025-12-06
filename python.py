import base64
import hashlib
from typing import Optional

class MessageEncrypter:
    """A collection of encryption/decryption methods"""
    
    # ============ CAESAR CIPHER ============
    @staticmethod
    def caesar_encrypt(message: str, shift: int = 3) -> str:
        """Shift each letter by a fixed number"""
        result = ""
        for char in message:
            if char.isalpha():
                ascii_offset = ord('A') if char.isupper() else ord('a')
                result += chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
            else:
                result += char
        return result
    
    @staticmethod
    def caesar_decrypt(message: str, shift: int = 3) -> str:
        """Decrypt Caesar cipher"""
        return MessageEncrypter.caesar_encrypt(message, -shift)
    
    # ============ VIGENÈRE CIPHER ============
    @staticmethod
    def vigenere_encrypt(message: str, key: str) -> str:
        """Encrypt using a keyword"""
        result = ""
        key = key.upper()
        key_index = 0
        
        for char in message:
            if char.isalpha():
                shift = ord(key[key_index % len(key)]) - ord('A')
                ascii_offset = ord('A') if char.isupper() else ord('a')
                result += chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
                key_index += 1
            else:
                result += char
        return result
    
    @staticmethod
    def vigenere_decrypt(message: str, key: str) -> str:
        """Decrypt Vigenère cipher"""
        result = ""
        key = key.upper()
        key_index = 0
        
        for char in message:
            if char.isalpha():
                shift = ord(key[key_index % len(key)]) - ord('A')
                ascii_offset = ord('A') if char.isupper() else ord('a')
                result += chr((ord(char) - ascii_offset - shift) % 26 + ascii_offset)
                key_index += 1
            else:
                result += char
        return result
    
    # ============ BASE64 ENCODING ============
    @staticmethod
    def base64_encrypt(message: str) -> str:
        """Encode message to Base64"""
        return base64.b64encode(message.encode()).decode()
    
    @staticmethod
    def base64_decrypt(message: str) -> str:
        """Decode Base64 message"""
        return base64.b64decode(message.encode()).decode()
    
    # ============ XOR CIPHER ============
    @staticmethod
    def xor_encrypt(message: str, key: str) -> str:
        """XOR encryption with a key"""
        result = ""
        for i, char in enumerate(message):
            result += chr(ord(char) ^ ord(key[i % len(key)]))
        return base64.b64encode(result.encode('latin-1')).decode()
    
    @staticmethod
    def xor_decrypt(message: str, key: str) -> str:
        """XOR decryption"""
        decoded = base64.b64decode(message.encode()).decode('latin-1')
        result = ""
        for i, char in enumerate(decoded):
            result += chr(ord(char) ^ ord(key[i % len(key)]))
        return result
    
    # ============ REVERSE CIPHER ============
    @staticmethod
    def reverse_encrypt(message: str) -> str:
        """Simply reverse the message"""
        return message[::-1]
    
    @staticmethod
    def reverse_decrypt(message: str) -> str:
        """Reverse back"""
        return message[::-1]
    
    # ============ ATBASH CIPHER ============
    @staticmethod
    def atbash_encrypt(message: str) -> str:
        """A becomes Z, B becomes Y, etc."""
        result = ""
        for char in message:
            if char.isalpha():
                if char.isupper():
                    result += chr(ord('Z') - (ord(char) - ord('A')))
                else:
                    result += chr(ord('z') - (ord(char) - ord('a')))
            else:
                result += char
        return result
    
    @staticmethod
    def atbash_decrypt(message: str) -> str:
        """Atbash is its own inverse"""
        return MessageEncrypter.atbash_encrypt(message)


# ============ INTERACTIVE MENU ============
def main():
    encrypter = MessageEncrypter()
    
    while True:
        print("\n" + "="*50)
        print("       MESSAGE ENCRYPTER/DECRYPTER")
        print("="*50)
        print("1. Caesar Cipher")
        print("2. Vigenère Cipher")
        print("3. Base64 Encoding")
        print("4. XOR Cipher")
        print("5. Reverse Cipher")
        print("6. Atbash Cipher")
        print("0. Exit")
        print("="*50)
        
        choice = input("Select method (0-6): ")
        
        if choice == "0":
            print("Goodbye!")
            break
        
        if choice not in ["1", "2", "3", "4", "5", "6"]:
            print("Invalid choice!")
            continue
        
        mode = input("Encrypt or Decrypt? (e/d): ").lower()
        message = input("Enter your message: ")
        
        try:
            if choice == "1":
                shift = int(input("Enter shift value (default 3): ") or "3")
                if mode == "e":
                    result = encrypter.caesar_encrypt(message, shift)
                else:
                    result = encrypter.caesar_decrypt(message, shift)
                    
            elif choice == "2":
                key = input("Enter keyword: ")
                if mode == "e":
                    result = encrypter.vigenere_encrypt(message, key)
                else:
                    result = encrypter.vigenere_decrypt(message, key)
                    
            elif choice == "3":
                if mode == "e":
                    result = encrypter.base64_encrypt(message)
                else:
                    result = encrypter.base64_decrypt(message)
                    
            elif choice == "4":
                key = input("Enter key: ")
                if mode == "e":
                    result = encrypter.xor_encrypt(message, key)
                else:
                    result = encrypter.xor_decrypt(message, key)
                    
            elif choice == "5":
                result = encrypter.reverse_encrypt(message)
                
            elif choice == "6":
                result = encrypter.atbash_encrypt(message)
            
            print("\n" + "-"*50)
            print(f"RESULT: {result}")
            print("-"*50)
            
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()