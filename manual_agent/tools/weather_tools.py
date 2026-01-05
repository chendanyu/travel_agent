"""
天气查询工具
"""

import json
import sys
import os

# 添加父目录到路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from base import tool


@tool(name="query_weather", description="查询指定城市的天气信息。支持城市：北京、上海。参数：city（城市名称字符串）")
def query_weather(city: str) -> str:
    """查询天气"""
    print(f"query_weather:{city}")
    try:
        # 获取项目根目录
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(current_dir)
        data_path = os.path.join(project_root, 'data', 'weather.json')

        with open(data_path, 'r', encoding='utf-8') as f:
            weather_data = json.load(f)

        if city not in weather_data:
            return f"抱歉，暂不支持查询 {city} 的天气信息。目前仅支持北京和上海。"

        data = weather_data[city]
        result = f"""
{city}当前天气情况：
🌡️ 温度：{data['temperature']}
☁️ 天气：{data['condition']}
💧 湿度：{data['humidity']}
🌬️ 风力：{data['wind']}
        """.strip()

        return result

    except FileNotFoundError:
        return "错误：天气数据文件未找到"
    except Exception as e:
        return f"查询天气时出错：{str(e)}"
