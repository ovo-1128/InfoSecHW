from PIL import Image


def read_txt(file_path):
    with open(file_path, 'rb') as file:
        content = file.read()
    return content


def read_image(file_path):
    image = Image.open(file_path)
    return image


def write_txt(file_path, content):
    with open(file_path, 'wb') as file:
        file.write(content)
    print("文字檔已成功寫入：", file_path)


def write_image(file_path, image):
    image.save(file_path)
    print("圖片檔已成功寫入：", file_path)


text_path = r"C:\Users\user\Downloads\Txt_File.txt"
image_path = r"C:\Users\user\Downloads\Img_File.bmp"

text_content = read_txt(text_path)
image_content = read_image(image_path)

write_txt(r"C:\Users\user\Downloads\New_Text_File.txt", text_content)
write_image(r"C:\Users\user\Downloads\New_Image_File.bmp", image_content)


# 文字檔轉ASCII
def txt_to_ascii(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        content = file.read()
        ascii_text = ','.join(str(ord(char)) for char in content)
    return ascii_text


text_path = r"C:\Users\user\Downloads\New_Text_File.txt"
ascii_content = txt_to_ascii(text_path)


def write_ascii_txt(file_path, ascii_content):
    with open(file_path, 'w', encoding='utf-8') as file:
        file.write(ascii_content)
    print("ASCII文字檔已成功寫入：", file_path)


ascii_text_path = r"C:\Users\user\Downloads\TXT_ASCII_File.txt"
write_ascii_txt(ascii_text_path, ascii_content)


# ASCII轉文字檔
def ascii_to_txt(ascii_content):
    chars = ascii_content.split(',')
    text = ''.join(chr(int(char)) for char in chars)
    return text


def write_txt_from_ascii(file_path, ascii_content):
    text = ascii_to_txt(ascii_content)
    with open(file_path, 'w', encoding='utf-8') as file:
        file.write(text)
    print("文字檔已成功從ASCII內容寫入：", file_path)


ascii_text_path = r"C:\Users\user\Downloads\Text_File_From_ASCII.txt"
write_txt_from_ascii(ascii_text_path, ascii_content)

# 單一 pixel 的 ASCII
image_path = r"C:\Users\user\Downloads\Img_File.bmp"
pixel_value = Image.open(image_path).getpixel((0, 0))
print("Pixel value at (0, 0):", pixel_value)


# 圖片轉ASCII
def bmp_to_gray_values(image_path):
    with Image.open(image_path) as img:
        img = img.convert('L')
        width, height = img.size
        gray_values = []
        for y in range(height):
            for x in range(width):
                pixel = img.getpixel((x, y))
                gray_values.append(str(pixel))
    return gray_values


# 寫檔
image_path = r"C:\Users\user\Downloads\Img_File.bmp"
gray_values = bmp_to_gray_values(image_path)


# print("Pixel values of image:", gray_values)

def write_ascii_to_txt(ascii_values, txt_file_path):
    with open(txt_file_path, 'w') as file:
        for ascii_value in ascii_values:
            file.write(str(ascii_value) + '\n')
    print("ASCII values have been written to:", txt_file_path)


txt_file_path = r"C:\Users\user\Downloads\Img_ASCII_File.txt"
write_ascii_to_txt(gray_values, txt_file_path)


# ASCII轉圖片
def txt_to_gray_values(txt_file_path):
    with open(txt_file_path, 'r') as file:
        lines = file.readlines()
        gray_values = [int(line.strip()) for line in lines]
    return gray_values


def create_image_from_gray_values(gray_values, width, height):
    img = Image.new('L', (width, height))
    pixels = img.load()
    index = 0
    for y in range(height):
        for x in range(width):
            pixels[x, y] = gray_values[index]
            index += 1
    return img


txt_file_path = r"C:\Users\user\Downloads\Img_ASCII_File.txt"
output_image_path = r"C:\Users\user\Downloads\Output_Image.bmp"
width = 512
height = 512

gray_values = txt_to_gray_values(txt_file_path)
image = create_image_from_gray_values(gray_values, width, height)
image.save(output_image_path)
print("Image saved to:", output_image_path)
