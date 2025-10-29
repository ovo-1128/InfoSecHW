def decimal_to_binary(n):
    if n == 0:
        return '0'
    binary_number = ''
    while n > 0:
        binary_number = str(n % 2) + binary_number
        n = n // 2
    return binary_number

def binary_to_decimal(binary_str):
    decimal_number = 0
    binary_str = binary_str[::-1]
    for i in range(len(binary_str)):
        decimal_number += int(binary_str[i]) * (2 ** i)
    return decimal_number

def main():
    while True:
        print("請選擇轉換方式:")
        print("1: 十進位轉二進位")
        print("2: 二進位轉十進位")
        print("0: 退出")
        choice = input("輸入你的選擇 (0, 1, 2): ")

        if choice == '1':
            decimal_number = int(input("輸入十進位數字: "))
            binary_representation = decimal_to_binary(decimal_number)
            print(f"{decimal_number} 的二進位表示是: {binary_representation}")
        elif choice == '2':
            binary_number = input("輸入二進位數字: ")
            decimal_representation = binary_to_decimal(binary_number)
            print(f"{binary_number} 的十進位表示是: {decimal_representation}")
        elif choice == '0':
            print("退出程式")
            break
        else:
            print("無效的選擇，請重試")

if __name__ == "__main__":
    main()
