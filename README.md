# Caesar Cipher Implementation

This project implements the classic Caesar Cipher encryption algorithm in Python. The Caesar Cipher is one of the simplest and most widely known encryption techniques, where each letter in the plaintext is shifted by a fixed number of positions in the alphabet.

## Features

- **Encryption**: Convert plain text to encrypted text using a shift value
- **Decryption**: Convert encrypted text back to plain text using the same shift value
- **User-friendly interface**: Interactive menu system for easy operation
- **Input validation**: Ensures shift values are within valid range (1-25)
- **Case preservation**: Maintains original letter case (uppercase/lowercase)
- **Non-alphabetic handling**: Preserves spaces, punctuation, and numbers

## How It Works

The Caesar Cipher works by shifting each letter in the alphabet by a fixed number of positions:

- **Encryption**: Each letter is shifted forward by the shift value
- **Decryption**: Each letter is shifted backward by the shift value

For example, with a shift of 3:
- A → D, B → E, C → F, ..., X → A, Y → B, Z → C
- The alphabet wraps around (Z goes to A)

## Files

- `caesar_cipher.py` - Main program with interactive interface
- `test_caesar.py` - Test file with example cases
- `README.md` - This documentation file

## Usage

### Running the Main Program

```bash
python caesar_cipher.py
```

The program will present a menu with three options:
1. **Encrypt a message** - Convert plain text to encrypted text
2. **Decrypt a message** - Convert encrypted text back to plain text
3. **Exit** - Close the program

### Running Tests

```bash
python test_caesar.py
```

This will run predefined test cases to demonstrate the cipher's functionality.

## Examples

### Example 1: Basic Encryption
- **Input**: "HELLO WORLD"
- **Shift**: 3
- **Output**: "KHOOR ZRUOG"

### Example 2: Basic Decryption
- **Input**: "KHOOR ZRUOG"
- **Shift**: 3
- **Output**: "HELLO WORLD"

### Example 3: Mixed Case
- **Input**: "Python Programming"
- **Shift**: 5
- **Output**: "Udymts Uwtlwfrrnsl"

## Algorithm Details

The implementation:
1. Preserves the case of letters (uppercase stays uppercase, lowercase stays lowercase)
2. Keeps non-alphabetic characters unchanged (spaces, punctuation, numbers)
3. Uses modular arithmetic to wrap around the alphabet
4. Supports shift values from 1 to 25

## Security Note

The Caesar Cipher is a very basic encryption method and is not secure for real-world applications. It can be easily broken by:
- Brute force (trying all 25 possible shifts)
- Frequency analysis
- Known plaintext attacks

This implementation is intended for educational purposes and understanding basic cryptography concepts.

## Requirements

- Python 3.x
- No external dependencies required

## How to Run

1. Make sure you have Python installed on your system
2. Open a terminal or command prompt
3. Navigate to the project directory
4. Run `python caesar_cipher.py` to start the interactive program
5. Follow the on-screen prompts to encrypt or decrypt messages 