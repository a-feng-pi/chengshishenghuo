"""
AI城市生活智能体 - 项目汇报PPT生成脚本
使用 python-pptx 生成
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

# 颜色定义 - Ocean Gradient 主题
PRIMARY = RGBColor(0x06, 0x5A, 0x82)       # 深蓝
SECONDARY = RGBColor(0x1C, 0x72, 0x93)     # 青蓝
ACCENT = RGBColor(0x21, 0x29, 0x5C)        # 午夜蓝
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_BG = RGBColor(0xF0, 0xF4, 0xF8)      # 浅灰蓝
DARK_TEXT = RGBColor(0x1E, 0x29, 0x3B)      # 深色文字
GRAY_TEXT = RGBColor(0x64, 0x74, 0x8B)      # 灰色文字
HIGHLIGHT = RGBColor(0x0E, 0xA5, 0xE9)      # 亮蓝高亮
CARD_BG = RGBColor(0xFF, 0xFF, 0xFF)
LOCAL_COLOR = RGBColor(0xF5, 0x9E, 0x0B)   # 橙黄
STUDENT_COLOR = RGBColor(0x3B, 0x82, 0xF6)  # 蓝色
COUPLE_COLOR = RGBColor(0xEC, 0x48, 0x99)   # 粉色
FOODIE_COLOR = RGBColor(0xEF, 0x44, 0x44)   # 红色
BACKPACK_COLOR = RGBColor(0x10, 0xB9, 0x81) # 绿色

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)


def add_bg(slide, color):
    """设置幻灯片背景色"""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, left, top, width, height, fill_color, line_color=None):
    """添加矩形"""
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if line_color:
        shape.line.color.rgb = line_color
    else:
        shape.line.fill.background()
    return shape


def add_rounded_rect(slide, left, top, width, height, fill_color):
    """添加圆角矩形"""
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.fill.background()
    return shape


def add_text_box(slide, left, top, width, height, text, font_size=18, color=DARK_TEXT,
                 bold=False, align=PP_ALIGN.LEFT, font_name="Microsoft YaHei"):
    """添加文本框"""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = align
    return txBox


def add_bullet_list(slide, left, top, width, height, items, font_size=16, color=DARK_TEXT):
    """添加要点列表"""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = item
        p.font.size = Pt(font_size)
        p.font.color.rgb = color
        p.font.name = "Microsoft YaHei"
        p.space_after = Pt(8)
        p.level = 0
    return txBox


# ============================================================
# Slide 1: 封面
# ============================================================
slide1 = prs.slides.add_slide(prs.slide_layouts[6])  # 空白布局
add_bg(slide1, ACCENT)

# 装饰条
add_rect(slide1, Inches(0), Inches(0), Inches(0.15), SLIDE_H, HIGHLIGHT)

# 主标题
add_text_box(slide1, Inches(1.5), Inches(1.8), Inches(10), Inches(1.2),
             "AI 城市生活智能体", font_size=48, color=WHITE, bold=True, align=PP_ALIGN.CENTER)

# 副标题
add_text_box(slide1, Inches(1.5), Inches(3.2), Inches(10), Inches(0.8),
             "Multi-Agent 多角色视角智能推荐系统", font_size=28, color=RGBColor(0x94, 0xA3, 0xB8),
             align=PP_ALIGN.CENTER)

# 分隔线
add_rect(slide1, Inches(5), Inches(4.2), Inches(3.333), Inches(0.04), HIGHLIGHT)

# 底部信息
add_text_box(slide1, Inches(1.5), Inches(4.8), Inches(10), Inches(0.5),
             "基于大语言模型 · 多智能体协作 · 高德地图实时数据", font_size=18,
             color=RGBColor(0x94, 0xA3, 0xB8), align=PP_ALIGN.CENTER)

add_text_box(slide1, Inches(1.5), Inches(5.8), Inches(10), Inches(0.5),
             "自然语言处理综合实践", font_size=20, color=WHITE, align=PP_ALIGN.CENTER)


# ============================================================
# Slide 2: 项目背景
# ============================================================
slide2 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide2, WHITE)

# 左侧装饰
add_rect(slide2, Inches(0), Inches(0), Inches(0.15), SLIDE_H, PRIMARY)
add_rect(slide2, Inches(0.15), Inches(0), Inches(0.04), SLIDE_H, HIGHLIGHT)

# 标题
add_text_box(slide2, Inches(0.8), Inches(0.4), Inches(6), Inches(0.7),
             "一、项目背景", font_size=36, color=PRIMARY, bold=True)

# 左栏 - 问题
add_rounded_rect(slide2, Inches(0.8), Inches(1.4), Inches(5.5), Inches(5.2), LIGHT_BG)
add_text_box(slide2, Inches(1.1), Inches(1.6), Inches(5), Inches(0.5),
             "痛点与需求", font_size=22, color=PRIMARY, bold=True)

problems = [
    "城镇化率超65%，城市生活信息过载",
    "传统搜索缺乏个性化理解能力",
    "用户需要花费大量时间筛选信息",
    "无法根据个人偏好和场景需求推荐",
    "现有工具无法提供多视角的差异化建议"
]
add_bullet_list(slide2, Inches(1.1), Inches(2.3), Inches(5), Inches(3.5),
                problems, font_size=16, color=DARK_TEXT)

# 右栏 - 机遇
add_rounded_rect(slide2, Inches(7), Inches(1.4), Inches(5.5), Inches(5.2), LIGHT_BG)
add_text_box(slide2, Inches(7.3), Inches(1.6), Inches(5), Inches(0.5),
             "技术与趋势", font_size=22, color=SECONDARY, bold=True)

opportunities = [
    "大语言模型 (LLM) 自然语言理解突破",
    "DeepSeek 等国产大模型能力提升",
    "高德地图API提供实时地理信息",
    "和风天气API提供精准气象数据",
    "多智能体 (Multi-Agent) 架构日趋成熟"
]
add_bullet_list(slide2, Inches(7.3), Inches(2.3), Inches(5), Inches(3.5),
                opportunities, font_size=16, color=DARK_TEXT)


# ============================================================
# Slide 3: 项目目标与创新点
# ============================================================
slide3 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide3, WHITE)

add_rect(slide3, Inches(0), Inches(0), Inches(0.15), SLIDE_H, PRIMARY)
add_rect(slide3, Inches(0.15), Inches(0), Inches(0.04), SLIDE_H, HIGHLIGHT)

add_text_box(slide3, Inches(0.8), Inches(0.4), Inches(8), Inches(0.7),
             "项目目标与创新点", font_size=36, color=PRIMARY, bold=True)

# 目标卡片
goals = [
    ("🏠", "多角色推荐", "5种城市生活角色\n差异化推荐策略"),
    ("🏙️", "多城市覆盖", "北京/上海/成都\n广州/西安 5城支持"),
    ("🤖", "智能对话", "自然语言交互\n多轮上下文感知"),
    ("📍", "地图导航", "高德地图集成\n一键查看路线"),
]

for i, (icon, title, desc) in enumerate(goals):
    x = Inches(0.8 + i * 3.1)
    card = add_rounded_rect(slide3, x, Inches(1.5), Inches(2.8), Inches(2.5), LIGHT_BG)
    add_text_box(slide3, x + Inches(0.3), Inches(1.7), Inches(2.2), Inches(0.6),
                 icon, font_size=36, color=PRIMARY, align=PP_ALIGN.CENTER)
    add_text_box(slide3, x + Inches(0.3), Inches(2.3), Inches(2.2), Inches(0.4),
                 title, font_size=20, color=PRIMARY, bold=True, align=PP_ALIGN.CENTER)
    add_text_box(slide3, x + Inches(0.3), Inches(2.9), Inches(2.2), Inches(1),
                 desc, font_size=14, color=GRAY_TEXT, align=PP_ALIGN.CENTER)

# 创新点
add_text_box(slide3, Inches(0.8), Inches(4.4), Inches(10), Inches(0.5),
             "核心创新", font_size=22, color=ACCENT, bold=True)

innovations = [
    "多智能体架构 + 角色化推荐策略 → 个性化服务",
    "本地知识 + 实时数据 + LLM推理 → 三层融合方案",
    "完善降级容错机制 → 外部服务不可用时仍可运行",
    "对话式交互 + 卡片化展示 → 自然流畅的用户体验"
]
add_bullet_list(slide3, Inches(0.8), Inches(5.0), Inches(11), Inches(2.5),
                innovations, font_size=16, color=DARK_TEXT)


# ============================================================
# Slide 4: 系统架构
# ============================================================
slide4 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide4, WHITE)

add_rect(slide4, Inches(0), Inches(0), Inches(0.15), SLIDE_H, PRIMARY)
add_rect(slide4, Inches(0.15), Inches(0), Inches(0.04), SLIDE_H, HIGHLIGHT)

add_text_box(slide4, Inches(0.8), Inches(0.4), Inches(8), Inches(0.7),
             "二、系统架构设计", font_size=36, color=PRIMARY, bold=True)

# 三层架构
layers = [
    ("前端展示层", "HTML5 + CSS3 + JavaScript\nFetch API异步通信\n响应式设计", RGBColor(0x0E, 0xA5, 0xE9)),
    ("后端服务层", "Flask RESTful API\n推荐引擎 · 智能体管理器\nLLM服务 · 地图服务", PRIMARY),
    ("数据层", "本地城市知识库\n高德地图API\n和风天气API\n降级容错策略", ACCENT),
]

for i, (title, desc, color) in enumerate(layers):
    y = Inches(1.5 + i * 1.8)
    # 左侧标签
    label = add_rounded_rect(slide4, Inches(0.8), y, Inches(2), Inches(1.5), color)
    add_text_box(slide4, Inches(0.8), y + Inches(0.4), Inches(2), Inches(0.5),
                 title, font_size=20, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    # 右侧内容
    add_rounded_rect(slide4, Inches(3.2), y, Inches(9), Inches(1.5), LIGHT_BG)
    add_text_box(slide4, Inches(3.5), y + Inches(0.2), Inches(8.5), Inches(1.2),
                 desc, font_size=15, color=DARK_TEXT)

# 箭头连接
for i in range(2):
    y = Inches(1.5 + (i + 1) * 1.8) - Inches(0.3)
    add_text_box(slide4, Inches(1.5), y, Inches(1), Inches(0.3),
                 "▼", font_size=20, color=GRAY_TEXT, align=PP_ALIGN.CENTER)

# 工作流程
add_text_box(slide4, Inches(0.8), Inches(6.3), Inches(11.5), Inches(0.8),
             "工作流: 用户选择城市和角色 → 推荐引擎分发请求 → 智能体结合本地知识+LLM推理 → 地图服务补充位置 → 整合结果返回前端",
             font_size=14, color=GRAY_TEXT, align=PP_ALIGN.CENTER)


# ============================================================
# Slide 5: 核心技术 - 多智能体
# ============================================================
slide5 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide5, WHITE)

add_rect(slide5, Inches(0), Inches(0), Inches(0.15), SLIDE_H, PRIMARY)
add_rect(slide5, Inches(0.15), Inches(0), Inches(0.04), SLIDE_H, HIGHLIGHT)

add_text_box(slide5, Inches(0.8), Inches(0.4), Inches(8), Inches(0.7),
             "三、核心技术 - 多智能体协作", font_size=36, color=PRIMARY, bold=True)

# 5个角色卡片
roles = [
    ("🏠", "本地老炮儿阿京", "隐藏好店\n性价比\n地道去处", LOCAL_COLOR),
    ("🎓", "学生党小新", "省钱攻略\n免费景点\n拍照打卡", STUDENT_COLOR),
    ("💑", "情侣档小甜", "浪漫约会\n精致体验\n甜蜜时光", COUPLE_COLOR),
    ("🍜", "美食博主老饕", "必吃探店\n菜品品鉴\n拍照出片", FOODIE_COLOR),
    ("🎒", "背包客阿远", "深度探索\n文化根脉\n路线规划", BACKPACK_COLOR),
]

for i, (icon, name, desc, color) in enumerate(roles):
    x = Inches(0.6 + i * 2.5)
    # 顶部色条
    add_rect(slide5, x, Inches(1.5), Inches(2.2), Inches(0.08), color)
    # 卡片
    add_rounded_rect(slide5, x, Inches(1.58), Inches(2.2), Inches(2.8), LIGHT_BG)
    add_text_box(slide5, x + Inches(0.2), Inches(1.7), Inches(1.8), Inches(0.5),
                 icon, font_size=32, color=color, align=PP_ALIGN.CENTER)
    add_text_box(slide5, x + Inches(0.2), Inches(2.2), Inches(1.8), Inches(0.4),
                 name, font_size=14, color=DARK_TEXT, bold=True, align=PP_ALIGN.CENTER)
    add_text_box(slide5, x + Inches(0.2), Inches(2.7), Inches(1.8), Inches(1.2),
                 desc, font_size=13, color=GRAY_TEXT, align=PP_ALIGN.CENTER)

# 协作机制说明
add_text_box(slide5, Inches(0.8), Inches(4.8), Inches(10), Inches(0.5),
             "协作机制", font_size=22, color=ACCENT, bold=True)

mechanism_items = [
    "BaseAgent 基类统一接口: get_recommendations() + get_system_prompt()",
    "AgentManager 动态加载智能体实例，根据用户选择的角色分配推荐策略",
    "每个智能体拥有独立的 System Prompt，约束输出为 JSON 结构化格式",
    "推荐流程: 本地知识库获取候选 → LLM精排筛选 → 地图服务补充导航信息",
    "多智能体并发推荐，汇总不同角色视角，标注'多视角推荐'标签"
]
add_bullet_list(slide5, Inches(0.8), Inches(5.3), Inches(11.5), Inches(2.5),
                mechanism_items, font_size=15, color=DARK_TEXT)


# ============================================================
# Slide 6: 核心技术 - LLM与数据融合
# ============================================================
slide6 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide6, WHITE)

add_rect(slide6, Inches(0), Inches(0), Inches(0.15), SLIDE_H, PRIMARY)
add_rect(slide6, Inches(0.15), Inches(0), Inches(0.04), SLIDE_H, HIGHLIGHT)

add_text_box(slide6, Inches(0.8), Inches(0.4), Inches(10), Inches(0.7),
             "核心技术 - LLM集成与数据融合", font_size=36, color=PRIMARY, bold=True)

# 左栏 - LLM
add_rounded_rect(slide6, Inches(0.8), Inches(1.5), Inches(5.5), Inches(5.2), LIGHT_BG)
add_text_box(slide6, Inches(1.1), Inches(1.7), Inches(5), Inches(0.5),
             "🤖 大语言模型集成", font_size=22, color=PRIMARY, bold=True)

llm_items = [
    "DeepSeek (OpenAI兼容API) 调用",
    "Prompt Engineering 约束JSON输出",
    "多轮对话上下文管理",
    "多视角推荐: 同一查询分发给多智能体",
    "降级: LLM不可用时回退本地随机推荐",
    "JSON解析容错: 提取有效片段"
]
add_bullet_list(slide6, Inches(1.1), Inches(2.4), Inches(5), Inches(3.5),
                llm_items, font_size=15, color=DARK_TEXT)

# 右栏 - 数据融合
add_rounded_rect(slide6, Inches(7), Inches(1.5), Inches(5.5), Inches(5.2), LIGHT_BG)
add_text_box(slide6, Inches(7.3), Inches(1.7), Inches(5), Inches(0.5),
             "📊 本地知识 + 实时数据融合", font_size=22, color=SECONDARY, bold=True)

data_items = [
    "本地知识库: 预设分类完整推荐数据",
    "高德地图API: 补充地址/营业时间/电话",
    "两类数据通过名称匹配关联",
    "本地数据 → 推荐依据 (事实基础)",
    "实时数据 → 导航支持 (实用信息)",
    "自动降级: API失败时回退纯本地模式"
]
add_bullet_list(slide6, Inches(7.3), Inches(2.4), Inches(5), Inches(3.5),
                data_items, font_size=15, color=DARK_TEXT)


# ============================================================
# Slide 7: 项目成果展示
# ============================================================
slide7 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide7, WHITE)

add_rect(slide7, Inches(0), Inches(0), Inches(0.15), SLIDE_H, PRIMARY)
add_rect(slide7, Inches(0.15), Inches(0), Inches(0.04), SLIDE_H, HIGHLIGHT)

add_text_box(slide7, Inches(0.8), Inches(0.4), Inches(8), Inches(0.7),
             "四、项目成果展示", font_size=36, color=PRIMARY, bold=True)

# 成果网格
achievements = [
    ("🏠", "5种角色推荐", "本地老饕/学生党/情侣/\n美食博主/背包客", LOCAL_COLOR),
    ("🏙️", "5座城市覆盖", "北京/上海/成都/\n广州/西安", STUDENT_COLOR),
    ("💬", "智能对话交互", "自然语言提问\n多轮上下文感知", COUPLE_COLOR),
    ("📍", "实时地图导航", "高德地图集成\n一键查看路线", FOODIE_COLOR),
    ("🗺️", "背包客路线规划", "多目的地行程\n交通方式估算", BACKPACK_COLOR),
    ("🎨", "优雅前端界面", "现代化Web设计\n多模块联动", HIGHLIGHT),
]

for i, (icon, title, desc, color) in enumerate(achievements):
    row = i // 3
    col = i % 3
    x = Inches(0.8 + col * 4.1)
    y = Inches(1.5 + row * 2.8)

    add_rect(slide7, x, y, Inches(3.6), Inches(0.08), color)
    add_rounded_rect(slide7, x, y + Inches(0.08), Inches(3.6), Inches(2.2), LIGHT_BG)
    add_text_box(slide7, x + Inches(0.3), y + Inches(0.2), Inches(1), Inches(0.5),
                 icon, font_size=28, color=color)
    add_text_box(slide7, x + Inches(0.3), y + Inches(0.7), Inches(3), Inches(0.4),
                 title, font_size=18, color=DARK_TEXT, bold=True)
    add_text_box(slide7, x + Inches(0.3), y + Inches(1.2), Inches(3), Inches(1),
                 desc, font_size=14, color=GRAY_TEXT)


# ============================================================
# Slide 8: 实验结果分析
# ============================================================
slide8 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide8, WHITE)

add_rect(slide8, Inches(0), Inches(0), Inches(0.15), SLIDE_H, PRIMARY)
add_rect(slide8, Inches(0.15), Inches(0), Inches(0.04), SLIDE_H, HIGHLIGHT)

add_text_box(slide8, Inches(0.8), Inches(0.4), Inches(8), Inches(0.7),
             "五、实验结果分析", font_size=36, color=PRIMARY, bold=True)

# 4个指标卡片
metrics = [
    ("推荐质量", "LLM增强推荐相关性\n显著提升，精准匹配\n场景化需求", "⭐⭐⭐⭐"),
    ("系统稳定性", "降级机制表现良好\nAPI不可用时仍\n可提供基本推荐", "⭐⭐⭐⭐"),
    ("响应速度", "LLM推理2-5秒\n本地查询<100ms\n地图API<500ms", "⭐⭐⭐"),
    ("多角色效果", "角色推荐差异明显\n重叠率低于20%\n验证架构有效性", "⭐⭐⭐⭐"),
]

for i, (title, desc, rating) in enumerate(metrics):
    x = Inches(0.8 + i * 3.1)
    add_rounded_rect(slide8, x, Inches(1.5), Inches(2.8), Inches(3), LIGHT_BG)
    add_text_box(slide8, x + Inches(0.2), Inches(1.7), Inches(2.4), Inches(0.4),
                 title, font_size=20, color=PRIMARY, bold=True, align=PP_ALIGN.CENTER)
    add_text_box(slide8, x + Inches(0.2), Inches(2.2), Inches(2.4), Inches(1.5),
                 desc, font_size=14, color=DARK_TEXT, align=PP_ALIGN.CENTER)
    add_text_box(slide8, x + Inches(0.2), Inches(3.7), Inches(2.4), Inches(0.4),
                 rating, font_size=18, color=LOCAL_COLOR, align=PP_ALIGN.CENTER)

# 改进方向
add_text_box(slide8, Inches(0.8), Inches(4.8), Inches(10), Inches(0.5),
             "效果改进方向", font_size=22, color=ACCENT, bold=True)

improvements = [
    "流式输出 (Streaming): 用户逐步看到生成内容，改善等待体验",
    "用户画像: 基于历史交互构建偏好模型，实现长期个性化推荐",
    "数据扩充: 增加更多城市和维度标签（价格区间、适合人群等）",
    "缓存优化: 高频查询结果缓存，降低响应延迟和API成本",
    "多模态交互: 支持图片输入和语音输入，提升移动端体验"
]
add_bullet_list(slide8, Inches(0.8), Inches(5.3), Inches(11.5), Inches(2.5),
                improvements, font_size=15, color=DARK_TEXT)


# ============================================================
# Slide 9: 技术栈
# ============================================================
slide9 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide9, WHITE)

add_rect(slide9, Inches(0), Inches(0), Inches(0.15), SLIDE_H, PRIMARY)
add_rect(slide9, Inches(0.15), Inches(0), Inches(0.04), SLIDE_H, HIGHLIGHT)

add_text_box(slide9, Inches(0.8), Inches(0.4), Inches(8), Inches(0.7),
             "开发工具与技术栈", font_size=36, color=PRIMARY, bold=True)

# 技术栈表格数据
tech_data = [
    ("后端框架", "Flask 3.0", "Web服务与RESTful API开发"),
    ("大语言模型", "DeepSeek (OpenAI兼容)", "智能推理与文本生成"),
    ("地图服务", "高德地图 Web服务API", "地理编码、POI搜索、导航"),
    ("天气服务", "和风天气API", "实时天气查询"),
    ("前端技术", "HTML5 / CSS3 / JavaScript", "响应式用户界面"),
    ("HTTP客户端", "Python Requests", "后端API调用"),
    ("编程语言", "Python 3.x", "后端业务逻辑"),
    ("开发环境", "VS Code + Git", "代码编写与版本管理"),
]

# 表头
add_rect(slide9, Inches(1.5), Inches(1.5), Inches(10), Inches(0.6), PRIMARY)
add_text_box(slide9, Inches(1.7), Inches(1.55), Inches(2.5), Inches(0.5),
             "类别", font_size=16, color=WHITE, bold=True)
add_text_box(slide9, Inches(4.5), Inches(1.55), Inches(3.5), Inches(0.5),
             "技术/工具", font_size=16, color=WHITE, bold=True)
add_text_box(slide9, Inches(8.5), Inches(1.55), Inches(3), Inches(0.5),
             "用途", font_size=16, color=WHITE, bold=True)

# 数据行
for i, (cat, tech, use) in enumerate(tech_data):
    y = Inches(2.1 + i * 0.55)
    bg_color = LIGHT_BG if i % 2 == 0 else WHITE
    add_rect(slide9, Inches(1.5), y, Inches(10), Inches(0.55), bg_color)
    add_text_box(slide9, Inches(1.7), y + Inches(0.05), Inches(2.5), Inches(0.45),
                 cat, font_size=14, color=PRIMARY, bold=True)
    add_text_box(slide9, Inches(4.5), y + Inches(0.05), Inches(3.5), Inches(0.45),
                 tech, font_size=14, color=DARK_TEXT)
    add_text_box(slide9, Inches(8.5), y + Inches(0.05), Inches(3), Inches(0.45),
                 use, font_size=14, color=GRAY_TEXT)


# ============================================================
# Slide 10: 实践总结
# ============================================================
slide10 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide10, WHITE)

add_rect(slide10, Inches(0), Inches(0), Inches(0.15), SLIDE_H, PRIMARY)
add_rect(slide10, Inches(0.15), Inches(0), Inches(0.04), SLIDE_H, HIGHLIGHT)

add_text_box(slide10, Inches(0.8), Inches(0.4), Inches(8), Inches(0.7),
             "六、实践总结", font_size=36, color=PRIMARY, bold=True)

# 5个收获卡片
takeaways = [
    ("01", "LLM工程化", "Prompt Engineering + 可靠架构\n才能让LLM能力真正落地", PRIMARY),
    ("02", "多智能体设计", "统一接口 + 个性化策略\n增删切换简洁高效", SECONDARY),
    ("03", "知识+推理融合", "本地知识提供事实基础\nLLM负责筛选推理", HIGHLIGHT),
    ("04", "容错降级思维", "先考虑失败场景\n核心链路不中断", LOCAL_COLOR),
    ("05", "前端体验重要", "信息架构 + 视觉层次\n交互反馈不可或缺", BACKPACK_COLOR),
]

for i, (num, title, desc, color) in enumerate(takeaways):
    x = Inches(0.6 + i * 2.5)
    add_rect(slide10, x, Inches(1.5), Inches(2.2), Inches(0.08), color)
    add_rounded_rect(slide10, x, Inches(1.58), Inches(2.2), Inches(2.5), LIGHT_BG)
    # 序号圆圈
    circle = slide10.shapes.add_shape(MSO_SHAPE.OVAL, x + Inches(0.7), Inches(1.8), Inches(0.8), Inches(0.8))
    circle.fill.solid()
    circle.fill.fore_color.rgb = color
    circle.line.fill.background()
    add_text_box(slide10, x + Inches(0.7), Inches(1.9), Inches(0.8), Inches(0.6),
                 num, font_size=22, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_text_box(slide10, x + Inches(0.2), Inches(2.7), Inches(1.8), Inches(0.4),
                 title, font_size=16, color=color, bold=True, align=PP_ALIGN.CENTER)
    add_text_box(slide10, x + Inches(0.2), Inches(3.1), Inches(1.8), Inches(0.9),
                 desc, font_size=12, color=GRAY_TEXT, align=PP_ALIGN.CENTER)

# 总结语
add_rounded_rect(slide10, Inches(0.8), Inches(4.5), Inches(11.5), Inches(2.2), ACCENT)
add_text_box(slide10, Inches(1.3), Inches(4.8), Inches(10.5), Inches(1.5),
             "本项目从需求分析、架构设计、核心开发到测试部署，完整经历了AI应用的全生命周期。\n"
             "项目巩固了自然语言处理和Web开发的技术能力，培养了系统化思维和工程化实践的习惯，\n"
             "为今后从事更复杂的AI工程化项目奠定了坚实基础。",
             font_size=16, color=WHITE, align=PP_ALIGN.CENTER)


# ============================================================
# Slide 11: 参考文献
# ============================================================
slide11 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide11, WHITE)

add_rect(slide11, Inches(0), Inches(0), Inches(0.15), SLIDE_H, PRIMARY)
add_rect(slide11, Inches(0.15), Inches(0), Inches(0.04), SLIDE_H, HIGHLIGHT)

add_text_box(slide11, Inches(0.8), Inches(0.4), Inches(8), Inches(0.7),
             "参考文献", font_size=36, color=PRIMARY, bold=True)

refs = [
    "[1] OpenAI. GPT-4 Technical Report[J]. arXiv preprint arXiv:2303.08774, 2023.",
    "[2] 高德地图. 高德开放平台Web服务API文档[EB/OL]. https://lbs.amap.com/api/webservice/summary.",
    "[3] Brown T, Mann B, Ryder N, et al. Language Models are Few-Shot Learners[C]. NeurIPS, 2020.",
    "[4] Lewis P, et al. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks[C]. NeurIPS, 2020.",
    "[5] Devlin J, et al. BERT: Pre-training of Deep Bidirectional Transformers[C]. NAACL-HLT, 2019.",
    "[6] 深度求索. DeepSeek大模型API文档[EB/OL]. https://platform.deepseek.com/api-docs.",
    "[7] Flask. Flask Web Development Framework[EB/OL]. https://flask.palletsprojects.com/.",
    "[8] 和风天气. 和风天气开发服务API文档[EB/OL]. https://dev.qweather.com/docs/.",
]
add_bullet_list(slide11, Inches(0.8), Inches(1.5), Inches(11), Inches(5),
                refs, font_size=14, color=DARK_TEXT)


# ============================================================
# Slide 12: 致谢
# ============================================================
slide12 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide12, ACCENT)

add_rect(slide12, Inches(0), Inches(0), Inches(0.15), SLIDE_H, HIGHLIGHT)

add_text_box(slide12, Inches(1.5), Inches(2.5), Inches(10), Inches(1.2),
             "感谢聆听", font_size=48, color=WHITE, bold=True, align=PP_ALIGN.CENTER)

add_rect(slide12, Inches(5), Inches(3.8), Inches(3.333), Inches(0.04), HIGHLIGHT)

add_text_box(slide12, Inches(1.5), Inches(4.2), Inches(10), Inches(0.6),
             "AI 城市生活智能体 | Multi-Agent 多角色视角推荐系统", font_size=20,
             color=RGBColor(0x94, 0xA3, 0xB8), align=PP_ALIGN.CENTER)

add_text_box(slide12, Inches(1.5), Inches(5.2), Inches(10), Inches(0.5),
             "Q & A", font_size=28, color=WHITE, align=PP_ALIGN.CENTER)


# ============================================================
# 保存文件
# ============================================================
output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "AI城市生活智能体_项目汇报.pptx")
prs.save(output_path)
print(f"PPT已生成: {output_path}")
