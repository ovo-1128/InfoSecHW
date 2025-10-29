import math
from collections import Counter


def calculate_entropy(data):
    # 計數每個符號的頻率
    counter = Counter(data)
    total_count = len(data)

    # 計算每個符號的概率
    probabilities = [count / total_count for count in counter.values()]

    # 計算熵
    entropy = -sum(p * math.log2(p) for p in probabilities if p > 0)

    return entropy


def read_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        data = file.read()
    return data


def write_file(file_path, content):
    with open(file_path, 'w', encoding='utf-8') as file:
        file.write(content)


def process_numbers(data):
    numbers = data.split('\n')  # 使用換行符號分割數字
    processed_text = ""
    for number in numbers:
        if number.strip():  # 檢查是否為非空行
            try:
                num = int(number)
                new_number = (num + 10) % 256
                char = chr(new_number)  # 將數字轉換為相應的 ASCII 符號
                processed_text += char
            except ValueError:
                # 如果無法轉換為整數，跳過該數字
                print(f"Skipping invalid number: {number}")
    return processed_text


if __name__ == "__main__":
    # 處理第二個檔案
    input_file_path = r"C:\Users\user\Downloads\Img_ASCII_File.txt"
    processed_file_path = r"C:\Users\user\Downloads\processed_img.txt"

    # 讀取文件內容
    data = read_file(input_file_path)
    print(f"\nOriginal data:\n{data}\n")

    # 處理數字並轉換為 ASCII 符號
    processed_text = process_numbers(data)

    # 打印處理後的文本以便調試
    print(f"Processed text:\n{processed_text}\n")

    # 將處理後的文本寫入新文件
    write_file(processed_file_path, processed_text)
    print("Processed text saved to:", processed_file_path)

    # 計算處理後文本的熵
    img_entropy = calculate_entropy(processed_text)

    # 打印處理後的文本和熵
    print(f"The entropy of the processed text is: {img_entropy}")
