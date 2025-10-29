from PIL import Image


# 讀取文字檔案
def read_txt(file_path):
    with open(file_path, 'rb') as file:
        content = file.read()
    return content


# 讀取圖片檔案
def read_image(file_path):
    image = Image.open(file_path)
    return image


# 寫入文字檔案
def write_txt(file_path, content):
    with open(file_path, 'wb') as file:
        file.write(content)
    print("文字檔已成功寫入：", file_path)


# 寫入圖片檔案
def write_image(file_path, image):
    image.save(file_path)
    print("圖片檔已成功寫入：", file_path)


text_path = r"C:\Users\user\Downloads\Txt_File.txt"
image_path = r"C:\Users\user\Downloads\Img_File.bmp"

text_content = read_txt(text_path)
image_content = read_image(image_path)

write_txt(r"C:\Users\user\Downloads\hw6txt", text_content)
write_image(r"C:\Users\user\Downloads\hw6img.bmp", image_content)



# 文字檔轉ASCII
def txt_to_ascii(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        content = file.read()
        ascii_text = ','.join(str(ord(char)) for char in content)
    return ascii_text


text_path = r"C:\Users\user\Downloads\Txt_File.txt"
ascii_content = txt_to_ascii(text_path)


def write_ascii_txt(file_path, ascii_content):
    with open(file_path, 'w', encoding='utf-8') as file:
        file.write(ascii_content)
    print("ASCII文字檔已成功寫入：", file_path)


ascii_text_path = r"C:\Users\user\Downloads\ASCII_File.txt"
write_ascii_txt(ascii_text_path, ascii_content)


# 圖片轉灰度值
def bmp_to_gray_values(image_path):
    with Image.open(image_path) as img:
        width, height = img.size
        gray_values = []
        for y in range(height):
            for x in range(width):
                pixel = img.getpixel((x, y))
                gray_values.append(str(pixel))
    return gray_values


# 轉換ASCII到二進制
def ascii_to_binary(ascii_content):
    binary_content = ''.join(format(ord(char), '08b') for char in ascii_content)
    return binary_content


# 轉換灰度值到二進制
def gray_values_to_binary(gray_values):
    binary_content = ''.join(format(int(value), '08b') for value in gray_values)
    return binary_content


# 加密轉置方法
def transposition_encrypt(binary_content):
    transposition_order = [2, 0, 3, 1, 4, 5, 7, 6]
    encrypted_content = ''
    for i in range(0, len(binary_content), 8):
        byte = binary_content[i:i + 8]
        if len(byte) == 8:
            encrypted_byte = ''.join(byte[j] for j in transposition_order)
            encrypted_content += encrypted_byte
    return encrypted_content


# 將二進制轉換為十進制
def binary_to_decimal(binary_content):
    decimal_values = []
    for i in range(0, len(binary_content), 8):
        byte = binary_content[i:i + 8]
        if len(byte) == 8:
            decimal_values.append(str(int(byte, 2)))
    return ','.join(decimal_values)


# 主函數
def main():
    # 轉換文字檔到二進制並加密
    ascii_content = txt_to_ascii(text_path)
    binary_ascii_content = ascii_to_binary(ascii_content)
    encrypted_ascii_content = transposition_encrypt(binary_ascii_content)
    decimal_ascii_content = binary_to_decimal(encrypted_ascii_content)
    write_txt(r"C:\Users\user\Downloads\hw6txt_File.txt", decimal_ascii_content.encode('utf-8'))

    # 轉換圖片灰度值到二進制並加密
    gray_values = bmp_to_gray_values(image_path)
    binary_gray_values = gray_values_to_binary(gray_values)
    encrypted_gray_values = transposition_encrypt(binary_gray_values)
    decimal_gray_values = binary_to_decimal(encrypted_gray_values)
    write_txt(r"C:\Users\user\Downloads\hw6imgFile.txt", decimal_gray_values.encode('utf-8'))


main()