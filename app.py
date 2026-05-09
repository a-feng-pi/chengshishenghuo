"""
AI 城市生活智能体 - Flask Web 应用
提供 Web 界面和 REST API，支持多角色视角推荐、实时天气、地图导航、智能对话
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from core.engine import RecommendationEngine
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
CORS(app)

engine = RecommendationEngine()


# ============================================================
# 页面路由
# ============================================================

@app.route("/")
def index():
    cities = engine.get_supported_cities()
    agents = engine.agent_manager.get_agent_info()
    services = engine.get_services_status()
    return render_template("index.html", cities=cities, agents=agents, services=services)


# ============================================================
# REST API
# ============================================================

@app.route("/api/cities", methods=["GET"])
def get_cities():
    cities = engine.get_supported_cities()
    result = []
    for city in cities:
        stats = engine.get_city_stats(city)
        weather = engine.get_weather(city)
        result.append({
            "name": city,
            "stats": stats,
            "overview": engine._get_city_overview(city),
            "season_info": engine._get_current_season_info(city),
            "weather": weather
        })
    return jsonify({"cities": result})


@app.route("/api/recommend", methods=["POST"])
def recommend():
    data = request.get_json()
    if not data:
        return jsonify({"error": "请提供JSON格式的请求数据"}), 400

    city = data.get("city", "")
    preference = data.get("preference", "")
    agent_keys = data.get("agents", None)
    role = data.get("role", None)

    if not city:
        return jsonify({"error": "请指定城市"}), 400
    if not preference:
        return jsonify({"error": "请描述您的偏好"}), 400

    if role and not agent_keys:
        result = engine.recommend_by_role(city, preference, role)
    else:
        result = engine.recommend(city, preference, agent_keys)
    return jsonify(result)


@app.route("/api/quick-recommend", methods=["GET"])
def quick_recommend():
    city = request.args.get("city", "")
    role = request.args.get("role", None)
    if not city:
        return jsonify({"error": "请指定城市"}), 400
    result = engine.quick_recommend(city, role)
    return jsonify(result)


@app.route("/api/detail/<item_id>", methods=["GET"])
def get_detail(item_id):
    result = engine.get_item_detail(item_id)
    if "error" in result:
        return jsonify(result), 404
    return jsonify(result)


@app.route("/api/search", methods=["GET"])
def search():
    city = request.args.get("city", "")
    keyword = request.args.get("keyword", "")
    category = request.args.get("category", None)
    if not city or not keyword:
        return jsonify({"error": "请提供城市和关键词"}), 400
    results = engine.search(city, keyword, category)
    return jsonify({"results": results, "total": len(results)})


@app.route("/api/agents", methods=["GET"])
def get_agents():
    agents = engine.agent_manager.get_agent_info()
    return jsonify({"agents": agents})


@app.route("/api/city-stats/<city>", methods=["GET"])
def get_city_stats(city):
    stats = engine.get_city_stats(city)
    return jsonify({"city": city, "stats": stats})


# ============================================================
# 新增 API - 天气 / 地图 / 对话 / 服务状态
# ============================================================

@app.route("/api/weather/<city>", methods=["GET"])
def get_weather(city):
    """获取城市实时天气"""
    weather = engine.get_weather(city)
    forecast = engine.get_weather_forecast(city)
    advice = engine._get_weather_advice(weather)
    return jsonify({
        "city": city,
        "weather": weather,
        "forecast": forecast,
        "advice": advice
    })


@app.route("/api/navigate", methods=["GET"])
def navigate():
    """获取导航链接"""
    address = request.args.get("address", "")
    city = request.args.get("city", "")
    name = request.args.get("name", "")

    result = {"amap_search_url": "", "amap_nav_url": ""}

    # 始终提供搜索链接（无需API Key）
    if name:
        import urllib.parse
        result["amap_search_url"] = (
            f"https://uri.amap.com/search?keyword={urllib.parse.quote(name)}&"
            f"city={urllib.parse.quote(city)}&src=cityLifeAgent"
        )

    # 如果高德可用，提供精确导航
    if address and engine.map_service and engine.map_service.is_available():
        geo = engine.map_service.geocode(address, city)
        if geo:
            result["lng"] = geo["lng"]
            result["lat"] = geo["lat"]
            result["formatted_address"] = geo.get("formatted_address", address)
            result["amap_nav_url"] = engine.map_service.get_navigate_url(
                0, 0, geo["lat"], geo["lng"], name or address
            )

    return jsonify(result)


@app.route("/api/chat", methods=["POST"])
def chat():
    """智能对话接口"""
    data = request.get_json()
    if not data:
        return jsonify({"error": "请提供JSON格式的请求数据"}), 400

    city = data.get("city", "")
    message = data.get("message", "")

    if not city or not message:
        return jsonify({"error": "请提供城市和消息内容"}), 400

    # 优先使用 LLM
    result = engine.smart_chat(city, message)

    # 如果LLM不可用，回退到本地推荐
    if not result.get("success"):
        rec_result = engine.recommend(city, message)
        comprehensive = rec_result.get("comprehensive_recommendation", {})
        response_parts = []

        for ps in comprehensive.get("perspective_summaries", []):
            response_parts.append(f"【{ps['perspective']}】{ps['agent_name']}：{ps['desc']}")

        if comprehensive.get("suggested_itinerary"):
            response_parts.append(f"\n{comprehensive['suggested_itinerary']}")

        agent_results = rec_result.get("agent_results", {})
        for key, ar in agent_results.items():
            insights = (ar.get("local_insights") or ar.get("student_insights") or
                       ar.get("couple_insights") or ar.get("foodie_insights") or
                       ar.get("backpacker_insights"))
            if insights:
                icon_map = {
                    "local_explorer": "🏠 本地人贴士",
                    "student_explorer": "🎓 学生党贴士",
                    "couple_explorer": "💑 情侣贴士",
                    "foodie_explorer": "🍜 美食贴士",
                    "backpacker_explorer": "🎒 背包客贴士"
                }
                header = icon_map.get(key, "💡 贴士")
                response_parts.append(f"\n{header}：")
                for tip in insights[:3]:
                    response_parts.append(f"  · {tip}")

        result = {
            "success": True,
            "reply": "\n".join(response_parts),
            "source": "local",
            "recommendations": comprehensive.get("top_recommendations", []),
            "active_agents": rec_result.get("active_agents", []),
            "timestamp": rec_result.get("timestamp", "")
        }

    return jsonify({
        "city": city,
        "user_message": message,
        **result
    })


@app.route("/api/services", methods=["GET"])
def get_services():
    """获取服务状态"""
    return jsonify(engine.get_services_status())


# ============================================================
# 错误处理
# ============================================================

@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "接口不存在"}), 404


@app.errorhandler(500)
def server_error(e):
    return jsonify({"error": "服务器内部错误"}), 500


if __name__ == "__main__":
    print("=" * 60)
    print("  AI 城市生活智能体 - Multi-Agent 多角色推荐系统")
    print("=" * 60)
    print(f"  支持城市: {', '.join(engine.get_supported_cities())}")
    print(f"  角色视角: {', '.join(a['name'] for a in engine.agent_manager.get_agent_info())}")

    services = engine.get_services_status()
    for key, svc in services.items():
        status = "[OK]" if svc["available"] else "[OFF]"
        print(f"  {svc['name']}: {status}")

    print(f"  访问地址: http://localhost:{Config.PORT}")
    print("=" * 60)
    app.run(host=Config.HOST, port=Config.PORT, debug=Config.DEBUG)
