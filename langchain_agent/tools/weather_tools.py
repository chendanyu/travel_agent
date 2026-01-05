import json
from typing import Optional
from langchain.tools import tool


@tool
def query_weather(city: str) -> str:
    """
    查询指定城市的天气信息

    Args:
        city: 城市名称，支持"北京"或"上海"

    Returns:
        包含温度、天气状况、湿度和风力的字符串
    """
    try:
        with open('data/weather.json', 'r', encoding='utf-8') as f:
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


if __name__ == "__main__":
    # 测试
    print(query_weather.invoke("北京"))
    print("\n" + "="*50 + "\n")
    print(query_weather.invoke("上海"))
