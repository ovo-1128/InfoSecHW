import os
import math
from collections import Counter

def calculate_entropy(file_path):
    # 讀取文件
    with open(file_path, 'r', encoding='utf-8') as file:
        content = file.read()

    # 獲取所有字符
    characters = list(content)

    # 計算字符頻率
    char_freq = Counter(characters)

    # 計算熵
    total_chars = len(characters)
    entropy = -sum((count / total_chars) * math.log2(count / total_chars) for count in char_freq.values() if count != 0)

    return entropy

# 設置路徑
path = r"C:\Users\user\Downloads\enfinal.txt"

# 計算路徑的熵
entropy = calculate_entropy(path)

print("Entropy:", entropy)
