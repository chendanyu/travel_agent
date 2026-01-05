"""
景点推荐工具
"""

import json
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from base import tool


@tool(name="recommend_attractions", description="推荐指定城市的旅游景点。支持北京、上海。参数：city（城市名称）")
def recommend_attractions(city: str) -> str:
    """推荐景点"""
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(current_dir)
        data_path = os.path.join(project_root, 'data', 'attractions.json')
        with open(data_path, 'r', encoding='utf-8') as f:
            attractions_data = json.load(f)

        if city not in attractions_data:
            return f"抱歉，暂没有 {city} 的景点推荐信息。目前仅支持北京和上海。"

        attractions = attractions_data[city]
        result = f"\n🏛️ {city}热门景点推荐：\n"
        result += "=" * 80 + "\n"

        for i, attraction in enumerate(attractions, 1):
            result += f"""
{i}. {attraction['name']} ({attraction['category']})
   📝 描述：{attraction['description']}
   💵 门票：¥{attraction['ticket_price']}
   ⏱️ 推荐游玩时长：{attraction['recommended_duration']}
            """.strip() + "\n\n"

        return result.strip()

    except FileNotFoundError:
        return "错误：景点数据文件未找到"
    except Exception as e:
        return f"推荐景点时出错：{str(e)}"


@tool(name="get_attraction_by_category", description="根据类别推荐景点。参数：city（城市名称）, category（景点类别，如'历史文化'、'自然风光'等）")
def get_attraction_by_category(city: str, category: str) -> str:
    """按类别推荐景点"""
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(current_dir)
        data_path = os.path.join(project_root, 'data', 'attractions.json')
        with open(data_path, 'r', encoding='utf-8') as f:
            attractions_data = json.load(f)

        if city not in attractions_data:
            return f"抱歉，暂没有 {city} 的景点推荐信息。"

        attractions = attractions_data[city]
        filtered = [a for a in attractions if a['category'] == category]

        if not filtered:
            return f"{city}没有 '{category}' 类别的景点。可选类别：历史文化、自然风光、园林艺术、城市风光、现代景观"

        result = f"\n🏛️ {city} - {category}类景点：\n"
        result += "=" * 80 + "\n"

        for i, attraction in enumerate(filtered, 1):
            result += f"""
{i}. {attraction['name']}
   📝 描述：{attraction['description']}
   💵 门票：¥{attraction['ticket_price']}
   ⏱️ 推荐游玩时长：{attraction['recommended_duration']}
            """.strip() + "\n\n"

        return result.strip()

    except Exception as e:
        return f"按类别查询景点时出错：{str(e)}"
