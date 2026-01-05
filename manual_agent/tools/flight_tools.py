"""
航班查询工具
"""

import json
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from base import tool


@tool(name="query_flights", description="查询两个城市之间的航班信息。支持北京和上海之间。参数：origin（出发城市）, destination（目的地城市）")
def query_flights(origin: str, destination: str) -> str:
    """查询航班"""
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(current_dir)
        data_path = os.path.join(project_root, 'data', 'flights.json')
        with open(data_path, 'r', encoding='utf-8') as f:
            flights_data = json.load(f)

        route = f"{origin}到{destination}"

        if route not in flights_data:
            return f"抱歉，没有找到从 {origin} 到 {destination} 的航班信息。目前仅支持北京和上海之间的航线。"

        flights = flights_data[route]
        result = f"\n{origin} → {destination} 航班信息：\n"
        result += "=" * 80 + "\n"

        for i, flight in enumerate(flights, 1):
            result += f"""
航班 {i}：
✈️ 航班号：{flight['flight_number']}
🏢 航空公司：{flight['airline']}
🕐 起飞时间：{flight['departure_time']}
🕑 到达时间：{flight['arrival_time']}
💰 价格：¥{flight['price']}
            """.strip() + "\n\n"

        return result.strip()

    except FileNotFoundError:
        return "错误：航班数据文件未找到"
    except Exception as e:
        return f"查询航班时出错：{str(e)}"


@tool(name="get_cheapest_flight", description="获取两个城市之间最便宜的航班。参数：origin（出发城市）, destination（目的地城市）")
def get_cheapest_flight(origin: str, destination: str) -> str:
    """获取最便宜航班"""
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(current_dir)
        data_path = os.path.join(project_root, 'data', 'flights.json')
        with open(data_path, 'r', encoding='utf-8') as f:
            flights_data = json.load(f)

        route = f"{origin}到{destination}"

        if route not in flights_data:
            return f"抱歉，没有找到从 {origin} 到 {destination} 的航班信息。"

        flights = flights_data[route]
        cheapest = min(flights, key=lambda x: x['price'])

        result = f"""
💎 {origin} → {destination} 最便宜的航班：
✈️ 航班号：{cheapest['flight_number']}
🏢 航空公司：{cheapest['airline']}
🕐 起飞时间：{cheapest['departure_time']}
🕑 到达时间：{cheapest['arrival_time']}
💰 价格：¥{cheapest['price']}
        """.strip()

        return result

    except Exception as e:
        return f"查询最便宜航班时出错：{str(e)}"
