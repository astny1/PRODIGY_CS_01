from caesar_cipher import caesar_cipher

def test_caesar_cipher():
    """Test the Caesar Cipher with some example cases."""
    
    print("Testing Caesar Cipher Implementation")
    print("=" * 40)
    
    # Test cases
    test_cases = [
        ("HELLO WORLD", 3, "encrypt"),
        ("KHOOR ZRUOG", 3, "decrypt"),
        ("Python Programming", 5, "encrypt"),
        ("Udymts Uwtlwfrrnsl", 5, "decrypt"),
        ("Caesar Cipher", 13, "encrypt"),
        ("Pnrfne Pvcure", 13, "decrypt"),
    ]
    
    for i, (text, shift, mode) in enumerate(test_cases, 1):
        result = caesar_cipher(text, shift, mode)
        print(f"Test {i}:")
        print(f"  Input: {text}")
        print(f"  Shift: {shift}")
        print(f"  Mode: {mode}")
        print(f"  Result: {result}")
        print()

if __name__ == "__main__":
    test_caesar_cipher() 