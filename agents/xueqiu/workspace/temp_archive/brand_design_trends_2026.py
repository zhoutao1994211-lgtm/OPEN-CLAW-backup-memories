# -*- coding: utf-8 -*-
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RgbColor
from pptx.enum.text import PP_ALIGN

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

BG_DARK = RgbColor(10, 10, 15)
TITLE_COLOR = RgbColor(255, 255, 255)
ACCENT_CYAN = RgbColor(0, 245, 255)
ACCENT_MAGENTA = RgbColor(255, 0, 128)
ACCENT_PURPLE = RgbColor(168, 85, 247)
TEXT_GRAY = RgbColor(156, 163, 175)

def add_dark_background(slide):
    from pptx.enum.shapes import MSO_SHAPE
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = BG_DARK
    bg.line.fill.background()

def add_accent_bar(slide, top, color):
    from pptx.enum.shapes import MSO_SHAPE
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), top, Inches(0.08), Inches(0.6))
    bar.fill.solid()
    bar.fill.fore_color.rgb = color
    bar.line.fill.background()

def set_style(para, size, color, bold=False):
    para.font.size = Pt(size)
    para.font.color.rgb = color
    para.font.bold = bold

# Slide 1: Cover
s1 = prs.slides.add_slide(prs.slide_layouts[6])
add_dark_background(s1)
tb = s1.shapes.add_textbox(Inches(0.8), Inches(2.5), Inches(11), Inches(1.5))
p = tb.text_frame.paragraphs[0]
p.text = "品牌设计最新调性调查报告"
set_style(p, 48, TITLE_COLOR, bold=True)

tb2 = s1.shapes.add_textbox(Inches(0.8), Inches(4.0), Inches(11), Inches(1))
p2 = tb2.text_frame.paragraphs[0]
p2.text = "2025-2026 设计趋势与品牌视觉演进"
set_style(p2, 24, ACCENT_CYAN)

tb3 = s1.shapes.add_textbox(Inches(0.8), Inches(5.5), Inches(11), Inches(0.5))
p3 = tb3.text_frame.paragraphs[0]
p3.text = "2026年3月"
set_style(p3, 16, TEXT_GRAY)

# Slide 2
s2 = prs.slides.add_slide(prs.slide_layouts[6])
add_dark_background(s2)
add_accent_bar(s2, Inches(2.2), ACCENT_CYAN)
tb = s2.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(11), Inches(0.8))
p = tb.text_frame.paragraphs[0]
p.text = "趋势一：渐变极简化"
set_style(p, 36, TITLE_COLOR, bold=True)

tb = s2.shapes.add_textbox(Inches(0.8), Inches(3.3), Inches(11), Inches(3))
p = tb.text_frame.paragraphs[0]
p.text = "核心特征"
set_style(p, 20, ACCENT_CYAN, bold=True)
for item in ["去繁从简：单色或双色渐变替代复杂纹理", "字母变体：Garamond、Caslon 等古典衬线体回潮", "灵活可变：Font Variable 技术实现单字重自适应", "动态logo：随场景自动变色的响应式品牌"]:
    pp = tb.text_frame.add_paragraph()
    pp.text = "• " + item
    set_style(pp, 16, TEXT_GRAY)

# Slide 3
s3 = prs.slides.add_slide(prs.slide_layouts[6])
add_dark_background(s3)
add_accent_bar(s3, Inches(2.2), ACCENT_MAGENTA)
tb = s3.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(11), Inches(0.8))
p = tb.text_frame.paragraphs[0]
p.text = "趋势二：前沿影像化"
set_style(p, 36, TITLE_COLOR, bold=True)

tb = s3.shapes.add_textbox(Inches(0.8), Inches(3.3), Inches(11), Inches(3.5))
p = tb.text_frame.paragraphs[0]
p.text = "AI 驱动视觉革命"
set_style(p, 20, ACCENT_MAGENTA, bold=True)
for item in ["AI生成图像：Midjourney、即梦主导品牌创意产出", "3D深度质感：玻璃态、氧化铝、毛玻璃材质表现科技感", "动态视觉：Lottie动画渗透UI/UX全场景", "品牌视频化：静态logo向动态品牌系统演进"]:
    pp = tb.text_frame.add_paragraph()
    pp.text = "• " + item
    set_style(pp, 16, TEXT_GRAY)

# Slide 4
s4 = prs.slides.add_slide(prs.slide_layouts[6])
add_dark_background(s4)
add_accent_bar(s4, Inches(2.2), RgbColor(255, 165, 0))
tb = s4.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(11), Inches(0.8))
p = tb.text_frame.paragraphs[0]
p.text = "趋势三：怀旧与未来融合"
set_style(p, 36, TITLE_COLOR, bold=True)

tb = s4.shapes.add_textbox(Inches(0.8), Inches(3.3), Inches(11), Inches(3.5))
p = tb.text_frame.paragraphs[0]
p.text = "复古未来主义"
set_style(p, 20, RgbColor(255, 165, 0), bold=True)
for item in ["80年代风格：孟菲斯图形、霓虹配色、故障艺术", "千禧美学：Y2K、高饱和渐变、圆润气泡", "中式未来：传统纹样 x 赛博光感", "手工质感：刻蚀印章、活字印刷、笔触肌理"]:
    pp = tb.text_frame.add_paragraph()
    pp.text = "• " + item
    set_style(pp, 16, TEXT_GRAY)

# Slide 5
s5 = prs.slides.add_slide(prs.slide_layouts[6])
add_dark_background(s5)
add_accent_bar(s5, Inches(2.2), ACCENT_PURPLE)
tb = s5.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(11), Inches(0.8))
p = tb.text_frame.paragraphs[0]
p.text = "趋势四：色彩系统化"
set_style(p, 36, TITLE_COLOR, bold=True)

tb = s5.shapes.add_textbox(Inches(0.8), Inches(3.3), Inches(11), Inches(3.5))
p = tb.text_frame.paragraphs[0]
p.text = "品牌色彩策略"
set_style(p, 20, ACCENT_PURPLE, bold=True)
for item in ["双主色模式：深色主品牌 + 亮色辅助系统", "色彩可访问性：WCAG 2.2 AA 对比度强制合规", "动态配色：数据驱动主题色自适应", "品牌色扩展：从2色到8色灵活梯度的系统化"]:
    pp = tb.text_frame.add_paragraph()
    pp.text = "• " + item
    set_style(pp, 16, TEXT_GRAY)

# Slide 6
s6 = prs.slides.add_slide(prs.slide_layouts[6])
add_dark_background(s6)
add_accent_bar(s6, Inches(2.2), RgbColor(34, 197, 94))
tb = s6.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(11), Inches(0.8))
p = tb.text_frame.paragraphs[0]
p.text = "趋势五：跨媒介统一"
set_style(p, 36, TITLE_COLOR, bold=True)

tb = s6.shapes.add_textbox(Inches(0.8), Inches(3.3), Inches(11), Inches(3.5))
p = tb.text_frame.paragraphs[0]
p.text = "全触点品牌体验"
set_style(p, 20, RgbColor(34, 197, 94), bold=True)
for item in ["Design Token：从设计工具到代码的语义化桥接", "响应式品牌：广告牌到社交头像自适应", "AI品牌一致性：品牌基因约束AI生成内容", "声音识别：品牌声纹系统"]:
    pp = tb.text_frame.add_paragraph()
    pp.text = "• " + item
    set_style(pp, 16, TEXT_GRAY)

# Slide 7
s7 = prs.slides.add_slide(prs.slide_layouts[6])
add_dark_background(s7)
add_accent_bar(s7, Inches(2.2), RgbColor(251, 191, 36))
tb = s7.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(11), Inches(0.8))
p = tb.text_frame.paragraphs[0]
p.text = "趋势六：字体排版进化"
set_style(p, 36, TITLE_COLOR, bold=True)

tb = s7.shapes.add_textbox(Inches(0.8), Inches(3.3), Inches(11), Inches(3.5))
p = tb.text_frame.paragraphs[0]
p.text = "中文 Typography 前沿"
set_style(p, 20, RgbColor(251, 191, 36), bold=True)
for item in ["高可读性系统：字间距规范 + 标点压缩 + 行高1.5-1.8倍", "中文可变字重：阿里妈妈数黑体、方正gidea变体", "标题字粗细化：正文字体精细到标题字重翻倍", "开源字体崛起：优语堂、思源宋体推动品牌定制化"]:
    pp = tb.text_frame.add_paragraph()
    pp.text = "• " + item
    set_style(pp, 16, TEXT_GRAY)

# Slide 8
s8 = prs.slides.add_slide(prs.slide_layouts[6])
add_dark_background(s8)
add_accent_bar(s8, Inches(2.2), RgbColor(248, 113, 113))
tb = s8.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(11), Inches(0.8))
p = tb.text_frame.paragraphs[0]
p.text = "趋势案例：标杆品牌"
set_style(p, 36, TITLE_COLOR, bold=True)

tb = s8.shapes.add_textbox(Inches(0.8), Inches(3.3), Inches(11), Inches(3.5))
p = tb.text_frame.paragraphs[0]
p.text = "2025-2026 视觉升级代表"
set_style(p, 20, RgbColor(248, 113, 113), bold=True)
for item in ["Spotify：深绿 x 荧光绿动态主题色系统", "Apple Intelligence：轻量玻璃拟态 + San Francisco Variable", "Meta：渐变背景 x 低饱和纯白字体的极简AI美学", "OpenAI：未来感字体 x 无限渐变光效", "各行业：中文字体品牌化 + IP化成为核心竞争力"]:
    pp = tb.text_frame.add_paragraph()
    pp.text = "• " + item
    set_style(pp, 16, TEXT_GRAY)

# Slide 9
s9 = prs.slides.add_slide(prs.slide_layouts[6])
add_dark_background(s9)
tb = s9.shapes.add_textbox(Inches(0.8), Inches(2.5), Inches(11), Inches(1))
p = tb.text_frame.paragraphs[0]
p.text = "品牌设计核心方向"
set_style(p, 40, TITLE_COLOR, bold=True)

tb = s9.shapes.add_textbox(Inches(0.8), Inches(3.8), Inches(11), Inches(2.5))
p = tb.text_frame.paragraphs[0]
p.text = "2025-2026 六大关键词"
set_style(p, 22, ACCENT_CYAN, bold=True)
p2 = tb.text_frame.add_paragraph()
p2.text = "极简化  ·  AI驱动  ·  动态化  ·  系统化  ·  跨媒介  ·  字体进化"
set_style(p2, 24, TITLE_COLOR)
p3 = tb.text_frame.add_paragraph()
p3.text = ""
p4 = tb.text_frame.add_paragraph()
p4.text = "品牌视觉正在从「静态标识」向「智能生命体」演进"
set_style(p4, 18, TEXT_GRAY)

import os
os.makedirs(r"C:\Users\Administrator\.openclaw\agents\xueqiu\workspace\outputs", exist_ok=True)
output_path = r"C:\Users\Administrator\.openclaw\agents\xueqiu\workspace\outputs\品牌设计最新调性调查报告_2026.pptx"
prs.save(output_path)
print(f"PPT saved: {output_path}")