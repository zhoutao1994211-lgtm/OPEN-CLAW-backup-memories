from PIL import Image, ImageDraw, ImageFont
import os

# 底图路径（用之前用户发的第一张图，无文字版本）
input_path = r"C:\Users\Administrator\.openclaw\media\inbound\52878f51-391c-4e83-b21e-cba21a720094.png"

# 桌面输出路径
output_path = r"C:\Users\Administrator\Desktop\触·感_展览海报.png"

# 加载图片
img = Image.open(input_path)
draw = ImageDraw.Draw(img)

# 获取图片尺寸
width, height = img.size

# 加载字体（使用系统字体）
# 思源黑体 Bold
try:
    font_cn = ImageFont.truetype(r"C:\Windows\Fonts\SourceHanSansCN-Bold.otf", 80)
    font_en = ImageFont.truetype(r"C:\Windows\Fonts Montserrat\Montserrat-Bold.ttf", 45)
    font_date = ImageFont.truetype(r"C:\Windows\Fonts\Montserrat\Montserrat-Regular.ttf", 30)
except:
    # 备用系统字体
    font_cn = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 80)
    font_en = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 45)
    font_date = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 30)

# 颜色（深棕 #4A3728）
text_color = (74, 55, 40)

# ===== 排版文字 =====
# 主标题：触 · 感
main_title = "触 · 感"
# 英文副标题
sub_title = "A RHETORIC OF HAND"
# 日期
date_text = "2025.09.13 — 2025.11.10"
# 地点
gallery_text = "Gallery"

# 计算文字位置（竖幅，上方排版）
padding = 80

# 主标题位置（上部中央）
bbox = draw.textbbox((0, 0), main_title, font=font_cn)
title_width = bbox[2] - bbox[0]
title_x = (width - title_width) // 2
title_y = height * 0.08
draw.text((title_x, title_y), main_title, font=font_cn, fill=text_color)

# 英文副标题（主标题下方，间距20px）
sub_y = title_y + 100
bbox_en = draw.textbbox((0, 0), sub_title, font=font_en)
sub_width = bbox_en[2] - bbox_en[0]
sub_x = (width - sub_width) // 2
draw.text((sub_x, sub_y), sub_title, font=font_en, fill=text_color)

# 日期（副标题下方）
date_y = sub_y + 60
bbox_date = draw.textbbox((0, 0), date_text, font=font_date)
date_width = bbox_date[2] - bbox_date[0]
date_x = (width - date_width) // 2
draw.text((date_x, date_y), date_text, font=font_date, fill=text_color)

# Gallery（最底部，居中）
gallery_y = height - 150
bbox_gallery = draw.textbbox((0, 0), gallery_text, font=font_date)
gallery_width = bbox_gallery[2] - bbox_gallery[0]
gallery_x = (width - gallery_width) // 2
draw.text((gallery_x, gallery_y), gallery_text, font=font_date, fill=text_color)

# 保存
img.save(output_path, "PNG", quality=95)
print(f"✅ 已保存到: {output_path}")
