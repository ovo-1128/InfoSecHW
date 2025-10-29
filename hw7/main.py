from PIL import Image, ImageDraw, ImageFont
import os
import tkinter as tk
from tkinter import filedialog
import textwrap


def add_watermark(image_path, text_file_path, output_path):
    # 读取图片
    with Image.open(image_path).convert("RGBA") as base_image:
        # 创建一个与图片大小相同的透明图层
        txt_layer = Image.new("RGBA", base_image.size, (255, 255, 255, 0))
        draw = ImageDraw.Draw(txt_layer)

        # 设置字体和大小（可以根据需要调整字体路径和大小）
        font_path = "arial.ttf"  # 或者你的字体路径
        font_size = 20  # 初始字体大小

        # 读取文本文件内容
        with open(text_file_path, 'r', encoding='utf-8') as file:
            text = file.read()

        # 确定水印的位置
        width, height = base_image.size
        max_width = width - 20  # 文字距离图片边缘的最大宽度
        max_height = height - 20  # 文字距离图片边缘的最大高度

        # 动态调整字体大小
        font = ImageFont.truetype(font_path, font_size)
        while True:
            # 计算换行后的文本尺寸
            wrapped_text = textwrap.fill(text, width=int(max_width / (font_size / 2)))
            text_size = draw.textbbox((0, 0), wrapped_text, font=font)
            text_width = text_size[2] - text_size[0]
            text_height = text_size[3] - text_size[1]
            if text_width <= max_width and text_height <= max_height:
                font_size += 1
                font = ImageFont.truetype(font_path, font_size)
            else:
                font_size -= 1
                font = ImageFont.truetype(font_path, font_size)
                break

        # 将文本内容按行宽进行换行
        wrapped_text = textwrap.fill(text, width=int(max_width / (font_size / 2)))

        # 添加文本水印到透明图层
        draw.text((10, 10), wrapped_text, font=font, fill=(255, 255, 255, 128))  # 白色字体，透明度128

        # 将水印图层叠加到基础图片上
        watermarked = Image.alpha_composite(base_image, txt_layer)

        # 保存新的图片
        watermarked = watermarked.convert("RGB")  # 转换为RGB模式以保存为JPEG
        watermarked.save(output_path)
        print(f"带水印的图片已保存: {output_path}")


def select_file(file_types):
    root = tk.Tk()
    root.withdraw()  # 隐藏主窗口
    file_path = filedialog.askopenfilename(filetypes=file_types)
    return file_path


def main():
    print("请选择图片文件...")
    image_path = select_file([("Image files", "*.jpg *.jpeg *.png *.bmp")])
    if not image_path:
        print("未选择图片文件")
        return

    print("请选择文本文件...")
    text_file_path = select_file([("Text files", "*.txt")])
    if not text_file_path:
        print("未选择文本文件")
        return

    # 设置输出文件路径
    output_path = os.path.splitext(image_path)[0] + "_watermarked.jpg"

    # 添加水印并保存图片
    add_watermark(image_path, text_file_path, output_path)


if __name__ == "__main__":
    main()
