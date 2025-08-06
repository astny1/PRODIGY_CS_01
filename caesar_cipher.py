def caesar_cipher(text, shift, mode):
    """
    Encrypt or decrypt text using Caesar Cipher algorithm.
    
    Args:
        text (str): The text to encrypt or decrypt
        shift (int): The number of positions to shift (positive for encryption, negative for decryption)
        mode (str): 'encrypt' or 'decrypt'
    
    Returns:
        str: The encrypted or decrypted text
    """
    result = ""
    
    # Handle the shift direction based on mode
    if mode.lower() == 'decrypt':
        shift = -shift
    
    for char in text:
        if char.isalpha():
            # Determine the base (a=97, A=65)
            base = ord('a') if char.islower() else ord('A')
            # Apply the shift and wrap around the alphabet
            shifted = (ord(char) - base + shift) % 26
            result += chr(base + shifted)
        else:
            # Keep non-alphabetic characters unchanged
            result += char
    
    return result

def main():
    """Main function to run the Caesar Cipher program."""
    print("=" * 50)
    print("           CAESAR CIPHER ENCRYPTION")
    print("=" * 50)
    print()
    
    while True:
        print("Choose an option:")
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Exit")
        print()
        
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == '1':
            # Encryption
            message = input("Enter the message to encrypt: ")
            while True:
                try:
                    shift = int(input("Enter the shift value (1-25): "))
                    if 1 <= shift <= 25:
                        break
                    else:
                        print("Shift value must be between 1 and 25.")
                except ValueError:
                    print("Please enter a valid number.")
            
            encrypted = caesar_cipher(message, shift, 'encrypt')
            print(f"\nOriginal message: {message}")
            print(f"Shift value: {shift}")
            print(f"Encrypted message: {encrypted}")
            
        elif choice == '2':
            # Decryption
            message = input("Enter the message to decrypt: ")
            while True:
                try:
                    shift = int(input("Enter the shift value (1-25): "))
                    if 1 <= shift <= 25:
                        break
                    else:
                        print("Shift value must be between 1 and 25.")
                except ValueError:
                    print("Please enter a valid number.")
            
            decrypted = caesar_cipher(message, shift, 'decrypt')
            print(f"\nEncrypted message: {message}")
            print(f"Shift value: {shift}")
            print(f"Decrypted message: {decrypted}")
            
        elif choice == '3':
            print("Thank you for using Caesar Cipher!")
            break
            
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")
        
        print("\n" + "-" * 50 + "\n")

if __name__ == "__main__":
    main() 