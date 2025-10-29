import os
import random

def read_file_and_convert_to_binary(filename):
    try:
        with open(filename, 'r') as file:
            content = file.read().strip().split(',')
            binary_values = [bin(int(byte))[2:].zfill(8) for byte in content]
            binary_string = ''.join(binary_values)
            return binary_string
    except FileNotFoundError:
        print("File not found!")
        return None

def generate_key_and_extend_to_match_length(file_length):
    # 生成 8 位的随机密钥并循环扩展以匹配文件长度
    key_length = 8
    key = ''.join([str(random.randint(0, 1)) for _ in range(key_length)])
    extended_key = (key * (file_length // key_length)) + key[:file_length % key_length]
    return extended_key

def xor_strings(str1, str2):
    # 对两个二进制字符串执行异或运算
    return ''.join('1' if bit1 != bit2 else '0' for bit1, bit2 in zip(str1, str2))

def save_to_file(filename, content):
    with open(filename, 'w') as file:
        file.write(content)

# Read the file and convert it to binary
file_content = read_file_and_convert_to_binary(r"C:\Users\user\Downloads\TXT_ASCII_File.txt")

if file_content:
    print("Binary content:", file_content)

    # Generate key and extend it to match the length of the file content
    extended_key = generate_key_and_extend_to_match_length(len(file_content))

    print("Generated Key:", extended_key)  # Print out the generated key

    # Perform XOR operation between the file content and the extended key
    encrypted_content = xor_strings(file_content, extended_key)

    # Save the encrypted content to a new file
    save_to_file(r"C:\Users\user\Downloads\encrypted_file.txt", encrypted_content)
    print("Encrypted file saved as 'encrypted_file.txt'")
