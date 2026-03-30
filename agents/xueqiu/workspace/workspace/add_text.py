# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import sys
import os

# 底图路径
input_path = r"C:\Users\Administrator\.openclaw\media\inbound\52878f51-391c-4e83-b21e-cba21a720094.png"
output_path = r"C:\Users\Administrator\Desktop\poster_output.png"

# 加载图片
img = Image.open(input_path)
draw = ImageDraw.Draw(img)
width, height = img.size

# 加载字体
try:
    font_cn = ImageFont.truetype(r"C:\Windows\Fonts\SourceHanSansCN-Bold.otf", 80)
except:
    try:
        font_cn = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 80)
    except:
        font_cn = ImageFont.truetype(r"C:\Windows\Fonts\seguisb.ttf", 80)

try:
    font_en = ImageFont.truetype(r"C:\Windows\Fonts\Montserraton-Bold.ttf", 45)
except:
    font_en = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 45)

try:
    font_date = ImageFont.truetype(r"C:\Windows\Fonts\Montserraton-Regular.ttf", 30)
except:
    font_date = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 30)

# 颜色 RGB(74, 55, 40)
text_color = (74, 55, 40)

# 文字内容
main_title = chr(35280) + " " + chr(24863)  # 触 · 感
sub_title = "A RHETORIC OF HAND"
date_text = "2025.09.13  " + chr(8212) + "  2025.11.10"  # 2025.09.13 — 2025.11.10
gallery_text = "Gallery"

# 排版位置
padding = 80

# 主标题
bbox = draw.textbbox((0, 0), main_title, font=font_cn)
title_width = bbox[2] - bbox[0]
title_x = (width - title_width) // 2
title_y = int(height * 0.08)
draw.text((title_x, title_y), main_title, font=font_cn, fill=text_color)

# 英文副标题
sub_y = title_y + 100
bbox_en = draw.textbbox((0, 0), sub_title, font=font_en)
sub_width = bbox_en[2] - bbox_en[0]
sub_x = (width - sub_width) // 2
draw.text((sub_x, sub_y), sub_title, font=font_en, fill=text_color)

# 日期
date_y = sub_y + 60
bbox_date = draw.textbbox((0, 0), date_text, font=font_date)
date_width = bbox_date[2] - bbox_date[0]
date_x = (width - date_width) // 2
draw.text((date_x, date_y), date_text, font=font_date, fill=text_color)

# Gallery
gallery_y = height - 150
bbox_gallery = draw.textbbox((0, 0), gallery_text, font=font_date)
gallery_width = bbox_gallery[2] - bbox_gallery[0]
gallery_x = (width - gallery_width) // 2
draw.text((gallery_x, gallery_y), gallery_text, font=font_date, fill=text_color)

# 保存
img.save(output_path, "PNG")
print("OK saved to:", output_path)
