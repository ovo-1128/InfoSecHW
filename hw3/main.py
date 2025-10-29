import os
import matplotlib.pyplot as plt
from PIL import Image

def read_file(file_path):
    try:
        with open(file_path, 'r') as file:
            content = file.read()
        return content
    except FileNotFoundError:
        print("找不到檔案。")
        return None

def read_image(file_path):
    try:
        image = Image.open(file_path)
        return image
    except FileNotFoundError:
        print("找不到檔案。")
        return None

def generate_histogram(data):
    histogram = {}
    total_items = len(data)
    for item in data:
        if isinstance(item, str):
            value = ord(item)
        else:
            value = item
        histogram[value] = histogram.get(value, 0) + 1
    for key in histogram:
        histogram[key] /= total_items
    return histogram

def plot_histogram(histogram):
    plt.bar(histogram.keys(), histogram.values())
    plt.xlabel('ASCII Code')
    plt.ylabel('Probability')
    plt.title('Histogram of ASCII Codes')
    plt.xlim(0, 255)
    plt.show()

def main():
    file_path = input("請輸入檔案的路徑: ").strip('"')
    if file_path.lower().endswith(('.txt', '.text')):
        text = read_file(file_path)
        if text:
            histogram = generate_histogram(text)
            plot_histogram(histogram)
            while True:
                user_input = input("請輸入一個數字來查看其 ASCII code 的機率 (輸入 'exit' 來結束): ").strip()
                if user_input.lower() == 'exit':
                    break
                try:
                    num = int(user_input)
                    if num in histogram:
                        print(f"數字 {num} 的 ASCII code 機率為: {histogram[num]}")
                    else:
                        print("找不到該數字的 ASCII code。")
                except ValueError:
                    print("輸入無效，請輸入一個有效的數字或 'exit' 來結束。")
    elif file_path.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
        image = read_image(file_path)
        if image:
            grayscale_image = image.convert('L')
            pixel_values = list(grayscale_image.getdata())
            histogram = generate_histogram(pixel_values)
            plot_histogram(histogram)
            num = int(input("請輸入一個數字來查看其 ASCII code 的機率: "))
            if num in histogram:
                print(f"數字 {num} 的 ASCII code 機率為: {histogram[num]}")
            else:
                print("找不到該數字的 ASCII code。")
    else:
        print("不支援的檔案格式。")

if __name__ == "__main__":
    main()
