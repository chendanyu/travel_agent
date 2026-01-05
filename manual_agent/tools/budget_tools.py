"""
预算计算工具
"""

import json
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from base import tool


@tool(name="calculate_flight_budget", description="计算往返机票总费用。参数：origin（出发城市）, destination（目的地城市）, passengers（乘客人数，默认1）")
def calculate_flight_budget(origin: str, destination: str, passengers: int = 1) -> str:
    """计算机票预算"""
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(current_dir)
        data_path = os.path.join(project_root, 'data', 'flights.json')
        with open(data_path, 'r', encoding='utf-8') as f:
            flights_data = json.load(f)

        route = f"{origin}到{destination}"
        return_route = f"{destination}到{origin}"

        if route not in flights_data or return_route not in flights_data:
            return f"抱歉，没有找到 {origin} 和 {destination} 之间的航班信息。"

        outbound_flights = flights_data[route]
        return_flights = flights_data[return_route]

        outbound_prices = [f['price'] for f in outbound_flights]
        return_prices = [f['price'] for f in return_flights]

        total_min = (min(outbound_prices) + min(return_prices)) * passengers
        total_max = (max(outbound_prices) + max(return_prices)) * passengers
        total_avg = ((sum(outbound_prices) / len(outbound_prices) +
                     sum(return_prices) / len(return_prices))) * passengers

        result = f"""
💰 {origin} ↔ {destination} 往返机票预算（{passengers}位乘客）：
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📉 经济方案：¥{total_min:.0f}（选择最便宜航班）
📊 平均预算：¥{total_avg:.0f}
📈 舒适方案：¥{total_max:.0f}（选择最贵航班）
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💡 提示：实际价格可能因航班选择而异，建议使用 query_flights 工具查看具体航班信息。
        """.strip()

        return result

    except FileNotFoundError:
        return "错误：航班数据文件未找到"
    except Exception as e:
        return f"计算预算时出错：{str(e)}"


@tool(name="calculate_total_budget", description="计算旅行总预算（机票+景点门票）。参数：origin（出发城市）, destination（目的地城市）, passengers（乘客人数，默认1）, attraction_count（计划游览的景点数量，默认0）")
def calculate_total_budget(origin: str, destination: str, passengers: int = 1,
                          attraction_count: int = 0) -> str:
    """计算总预算"""
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(current_dir)

        # 获取航班预算
        flights_path = os.path.join(project_root, 'data', 'flights.json')
        with open(flights_path, 'r', encoding='utf-8') as f:
            flights_data = json.load(f)

        route = f"{origin}到{destination}"
        return_route = f"{destination}到{origin}"

        if route not in flights_data or return_route not in flights_data:
            return f"抱歉，没有找到 {origin} 和 {destination} 之间的航班信息。"

        outbound_flights = flights_data[route]
        return_flights = flights_data[return_route]

        avg_flight_cost = ((sum([f['price'] for f in outbound_flights]) / len(outbound_flights) +
                           sum([f['price'] for f in return_flights]) / len(return_flights)) *
                           passengers * 2)

        # 获取景点门票费用
        attraction_cost = 0
        if attraction_count > 0:
            attractions_path = os.path.join(project_root, 'data', 'attractions.json')
            with open(attractions_path, 'r', encoding='utf-8') as f:
                attractions_data = json.load(f)

            if destination in attractions_data:
                attractions = attractions_data[destination]
                attractions_sorted = sorted(attractions, key=lambda x: x['ticket_price'], reverse=True)

                for i in range(min(attraction_count, len(attractions_sorted))):
                    attraction_cost += attractions_sorted[i]['ticket_price'] * passengers

        total_budget = avg_flight_cost + attraction_cost

        result = f"""
💰 {origin} → {destination} 旅行总预算（{passengers}位乘客）
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✈️ 往返机票（平均）：¥{avg_flight_cost:.0f}
🎫 景点门票（{attraction_count}个）：¥{attraction_cost:.0f}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💵 总预算：¥{total_budget:.0f}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💡 提示：这仅包含交通和景点门票费用，不含住宿、餐饮等开销。
        """.strip()

        return result

    except FileNotFoundError:
        return "错误：数据文件未找到"
    except Exception as e:
        return f"计算总预算时出错：{str(e)}"
