def split_text(input_path, output_path):
    try:
        # 讀取原始檔案內容
        with open(input_path, 'rb') as f:
            content = f.read()

        # 將內容每8位元分開，並轉換為ASCII碼
        ascii_content = [content[i:i+8] for i in range(0, len(content), 8)]
        ascii_content = [chr(int(chunk, 2)) for chunk in ascii_content]

        # 將結果寫入新檔案
        with open(output_path, 'wb') as f:
            for char in ascii_content:
                f.write(char.encode())

        print("轉換完成，請檢查新檔案：", output_path)
    except Exception as e:
        print("發生錯誤：", str(e))

# 輸入原始檔案路徑和新檔案路徑
input_path = input("請輸入原始檔案路徑：")
output_path = input("請輸入新檔案路徑：")

split_text(input_path, output_path)
