"""
AI 城市生活智能体 - 配置文件
"""
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    # 应用配置
    SECRET_KEY = os.getenv("SECRET_KEY", "city-life-agent-2026")
    DEBUG = os.getenv("DEBUG", "True").lower() == "true"
    HOST = os.getenv("HOST", "0.0.0.0")
    PORT = int(os.getenv("PORT", 5000))

    # 数据配置
    DATA_DIR = os.path.join(os.path.dirname(__file__), "data")

    # ============================================================
    # LLM 配置 - DeepSeek（兼容 OpenAI API 格式）
    # ============================================================
    LLM_API_KEY = os.getenv("LLM_API_KEY", "")
    LLM_BASE_URL = os.getenv("LLM_BASE_URL", "https://api.deepseek.com")
    LLM_MODEL = os.getenv("LLM_MODEL", "deepseek-chat")
    LLM_ENABLED = bool(os.getenv("LLM_API_KEY", ""))

    # ============================================================
    # 高德地图 API
    # ============================================================
    AMAP_API_KEY = os.getenv("AMAP_API_KEY", "")
    AMAP_ENABLED = bool(os.getenv("AMAP_API_KEY", ""))

    # ============================================================
    # 天气 API（和风天气）
    # ============================================================
    WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "")
    WEATHER_ENABLED = bool(os.getenv("WEATHER_API_KEY", ""))

    # 城市列表
    SUPPORTED_CITIES = [
        "北京", "上海", "广州", "深圳", "成都",
        "杭州", "重庆", "西安", "南京", "武汉",
        "长沙", "苏州", "厦门", "青岛", "大连"
    ]

    # Agent 角色（用户视角）
    AGENT_ROLES = {
        "local_explorer": "本地老炮儿阿京",
        "student_explorer": "学生党小新",
        "couple_explorer": "情侣档小甜",
        "foodie_explorer": "美食博主老饕",
        "backpacker_explorer": "背包客阿远"
    }

    # 城市名 -> 和风天气城市ID映射
    WEATHER_CITY_IDS = {
        "北京": "101010100", "上海": "101020100", "广州": "101280101",
        "深圳": "101280601", "成都": "101270101", "杭州": "101210101",
        "重庆": "101040100", "西安": "101110101", "南京": "101190101",
        "武汉": "101200101", "长沙": "101250101", "苏州": "101190401",
        "厦门": "101230201", "青岛": "101120201", "大连": "101070201"
    }

    # 城市名 -> 经纬度（高德地理编码）
    CITY_COORDS = {
        "北京": {"lng": 116.397428, "lat": 39.90923},
        "上海": {"lng": 121.473701, "lat": 31.230416},
        "广州": {"lng": 113.264385, "lat": 23.129112},
        "深圳": {"lng": 114.057868, "lat": 22.543099},
        "成都": {"lng": 104.065735, "lat": 30.659462},
        "杭州": {"lng": 120.153576, "lat": 30.287459},
        "重庆": {"lng": 106.551556, "lat": 29.563009},
        "西安": {"lng": 108.948024, "lat": 34.263161},
        "南京": {"lng": 118.767413, "lat": 32.041544},
        "武汉": {"lng": 114.298572, "lat": 30.584355},
        "长沙": {"lng": 112.982279, "lat": 28.19409},
        "苏州": {"lng": 120.619585, "lat": 31.299379},
        "厦门": {"lng": 118.089421, "lat": 24.479833},
        "青岛": {"lng": 120.382639, "lat": 36.067082},
        "大连": {"lng": 121.618622, "lat": 38.91459}
    }
