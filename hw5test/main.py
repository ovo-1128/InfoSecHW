def xor_strings(str1, str2):
    # Perform XOR operation on two binary strings
    return ''.join('1' if bit1 != bit2 else '0' for bit1, bit2 in zip(str1, str2))

def convert_to_ascii(binary_string):
    # Convert binary string to ASCII characters
    ascii_chars = [chr(int(binary_string[i:i+8], 2)) for i in range(0, len(binary_string), 8)]
    return ''.join(ascii_chars)

def decrypt_file(filename, key):
    try:
        with open(filename, 'r') as file:
            content = file.read().strip()
            decrypted_content = xor_strings(content, key * (len(content) // 8))
            return decrypted_content
    except FileNotFoundError:
        print("File not found!")
        return None

def save_decrypted_content(filename, decrypted_content):
    try:
        with open(filename, 'w') as file:
            ascii_content = convert_to_ascii(decrypted_content)
            file.write(ascii_content)
            print("Decrypted content saved as:", filename)
    except:
        print("Error occurred while saving decrypted content.")

# Input 8-bit key and file path
key = input("Enter 8-bit key: ")
file_path = input("Enter file path to decrypt: ").strip('"')

# Decrypt the file content
decrypted_content = decrypt_file(file_path, key)

if decrypted_content:
    # Save the decrypted content to a new file
    save_decrypted_content("decrypted_file.txt", decrypted_content)
