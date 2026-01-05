import json
from typing import Optional
from langchain.tools import tool


@tool
def query_flights(origin: str, destination: str) -> str:
    """
    查询两个城市之间的航班信息

    Args:
        origin: 出发城市，支持"北京"或"上海"
        destination: 目的地城市，支持"北京"或"上海"

    Returns:
        包含航班号、航空公司、时间、价格的航班列表
    """
    try:
        with open('data/flights.json', 'r', encoding='utf-8') as f:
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


@tool
def get_cheapest_flight(origin: str, destination: str) -> str:
    """
    获取两个城市之间最便宜的航班

    Args:
        origin: 出发城市，支持"北京"或"上海"
        destination: 目的地城市，支持"北京"或"上海"

    Returns:
        最便宜航班的信息
    """
    try:
        with open('data/flights.json', 'r', encoding='utf-8') as f:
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


if __name__ == "__main__":
    # 测试
    print(query_flights.invoke({"origin": "北京", "destination": "上海"}))
    print("\n" + "="*80 + "\n")
    print(get_cheapest_flight.invoke({"origin": "北京", "destination": "上海"}))
