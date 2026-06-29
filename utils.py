import os
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

def save_cv_image_chinese(file_path: str, cv_img):
    """PIL中转保存，支持中文路径/文件名"""
    rgb_img = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)
    pil_img = Image.fromarray(rgb_img)
    try:
        pil_img.save(file_path)
        return True
    except Exception as e:
        print(f"图片保存失败：{e}")
        return False

def draw_chinese_text(cv_img, text_list, start_y, line_gap=26, font_size=14, white_stroke=True):
    """在OpenCV图上绘制中文，带黑色描边"""
    h, w = cv_img.shape[:2]
    pil_img = Image.fromarray(cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB))
    draw = ImageDraw.Draw(pil_img)

    font = None
    font_paths = []
    if os.name == "nt":
        font_paths = [r"C:\Windows\Fonts\msyh.ttc", r"C:\Windows\Fonts\simhei.ttf"]
    else:
        font_paths = [
            "/System/Library/Fonts/PingFang.ttc",
            "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"
        ]
    for fp in font_paths:
        if os.path.exists(fp):
            font = ImageFont.truetype(fp, font_size)
            break
    if font is None:
        font = ImageFont.load_default()

    y = start_y
    for line in text_list:
        if white_stroke:
            for offset_x in [-1, 0, 1]:
                for offset_y in [-1, 0, 1]:
                    draw.text((20 + offset_x, y + offset_y), line, font=font, fill=(0, 0, 0))
        draw.text((20, y), line, font=font, fill=(255, 255, 255))
        y += line_gap

    return cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)

def get_system_font_list():
    """返回系统可用中文字体列表，用于PDF渲染"""
    font_paths = []
    if os.name == "nt":
        font_paths = [
            ("msyh", r"C:\Windows\Fonts\msyh.ttc"),
            ("simhei", r"C:\Windows\Fonts\simhei.ttf")
        ]
    else:
        font_paths = [
            ("wqy", "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"),
            ("pingfang", "/System/Library/Fonts/PingFang.ttc"),
            ("stheitisc", "/Library/Fonts/STHeitiMedium.ttc")
        ]
    return font_paths