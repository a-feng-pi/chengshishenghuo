# AI 城市生活智能体

> Multi-Agent 城市生活推荐系统 — 多智能体协同工作，为您提供个性化的城市美食、旅游、文化和生活服务推荐

## 项目简介

本项目是一个基于 **Multi-Agent 架构** 的 AI 城市生活推荐系统，包含 4 个专业智能体：

| 智能体 | 角色 | 专长 |
|--------|------|------|
| 🍜 美食达人小味 | Food Expert | 地方菜系、餐厅推荐、小吃攻略、饮食文化 |
| 🗺️ 旅游向导小旅 | Travel Guide | 景点推荐、行程规划、旅游攻略、历史文化 |
| 🎭 文化大使小文 | Culture Ambassador | 历史文化、艺术展览、民俗体验、非遗文化 |
| 🏠 生活管家小智 | Life Assistant | 购物推荐、休闲活动、运动健身、生活服务 |

## 系统架构

```
┌──────────────────────────────────────────────────┐
│                  Web 前端界面                      │
│          (HTML + CSS + JavaScript)                │
├──────────────────────────────────────────────────┤
│                Flask REST API                     │
│  /api/recommend  /api/search  /api/chat          │
├──────────────────────────────────────────────────┤
│              核心推荐引擎 (Engine)                  │
│        意图检测 → Agent调度 → 结果聚合              │
├──────────┬──────────┬──────────┬─────────────────┤
│ FoodExpert│TravelGuide│CultureAmb│LifeAssistant   │
│ 美食达人  │ 旅游向导   │ 文化大使  │ 生活管家        │
├──────────┴──────────┴──────────┴─────────────────┤
│               数据层 (真实城市数据)                 │
│  美食数据 │ 景点数据 │ 文化数据 │ 生活服务 │ 评论数据 │
└──────────────────────────────────────────────────┘
```

## 支持城市

- 🏛️ **北京** — 故宫、长城、全聚德、护国寺小吃
- 🌆 **上海** — 外滩、东方明珠、南翔小笼、本帮菜
- 🐼 **成都** — 大熊猫基地、宽窄巷子、火锅、川剧变脸
- 🍵 **广州** — 广州塔、早茶、沙面岛、粤菜
- ⚔️ **西安** — 兵马俑、大唐不夜城、肉夹馍、泡馍

## 快速启动

### 1. 安装依赖

```bash
cd ai-city-life-agent
pip install -r requirements.txt
```

### 2. 启动服务

```bash
python app.py
```

### 3. 访问界面

浏览器打开 http://localhost:5000

## API 接口

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/recommend` | 智能推荐（传入城市+偏好） |
| GET | `/api/quick-recommend?city=北京&category=food` | 快速推荐 |
| GET | `/api/detail/<item_id>` | 获取推荐项详情 |
| GET | `/api/search?city=北京&keyword=火锅` | 搜索推荐项 |
| POST | `/api/chat` | 对话式推荐 |
| GET | `/api/cities` | 获取支持的城市列表 |
| GET | `/api/agents` | 获取Agent信息 |

### 推荐请求示例

```json
POST /api/recommend
{
    "city": "北京",
    "preference": "想吃烤鸭，想逛故宫",
    "agents": ["food_expert", "travel_guide"]
}
```

## 项目结构

```
ai-city-life-agent/
├── app.py                  # Flask Web 应用入口
├── config.py               # 配置文件
├── requirements.txt        # 依赖列表
├── .env.example           # 环境变量示例
├── agents/                # Multi-Agent 系统
│   ├── base_agent.py      # Agent 基类
│   ├── food_expert.py     # 美食达人
│   ├── travel_guide.py    # 旅游向导
│   ├── life_assistant.py  # 生活管家
│   ├── culture_ambassador.py  # 文化大使
│   └── agent_manager.py   # Agent 管理器
├── core/
│   └── engine.py          # 核心推荐引擎
├── data/
│   └── city_data.py       # 真实城市数据
├── static/
│   ├── css/style.css      # 样式表
│   └── js/app.js          # 前端逻辑
├── templates/
│   └── index.html         # 主页面模板
└── utils/
```

## 技术栈

- **后端**: Python 3.10+ / Flask
- **前端**: HTML5 + CSS3 + JavaScript (原生)
- **架构**: Multi-Agent 系统
- **数据**: 真实中国城市数据（餐厅、景点、文化活动、生活服务、用户评论）

## 核心特性

1. **Multi-Agent 协作**: 4个专业智能体各司其职，根据用户意图自动调度
2. **意图识别**: 自动分析用户偏好，匹配最合适的智能体
3. **相关度评分**: 综合名称、分类、标签、描述、评分等多维度计算推荐相关度
4. **季节感知**: 根据当前季节推荐最合适的活动
5. **真实数据**: 基于真实中国城市的餐厅、景点、文化活动数据
6. **综合行程规划**: 自动生成一日/两日综合行程建议
