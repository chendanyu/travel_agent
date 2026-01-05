"""
测试脚本 - 验证各个工具的功能
"""


def test_weather_tools():
    """测试天气查询工具"""
    from tools.weather_tools import query_weather

    print("="*80)
    print("测试天气查询工具")
    print("="*80)

    print("\n1. 查询北京天气：")
    print(query_weather.invoke("北京"))

    print("\n2. 查询上海天气：")
    print(query_weather.invoke("上海"))


def test_flight_tools():
    """测试航班查询工具"""
    from tools.flight_tools import query_flights, get_cheapest_flight

    print("\n" + "="*80)
    print("测试航班查询工具")
    print("="*80)

    print("\n1. 查询北京到上海的航班：")
    print(query_flights.invoke({"origin": "北京", "destination": "上海"}))

    print("\n2. 查询上海到北京的航班：")
    print(query_flights.invoke({"origin": "上海", "destination": "北京"}))

    print("\n3. 查询最便宜的航班（北京到上海）：")
    print(get_cheapest_flight.invoke({"origin": "北京", "destination": "上海"}))


def test_attraction_tools():
    """测试景点推荐工具"""
    from tools.attraction_tools import recommend_attractions, get_attraction_by_category

    print("\n" + "="*80)
    print("测试景点推荐工具")
    print("="*80)

    print("\n1. 推荐北京的景点：")
    print(recommend_attractions.invoke("北京"))

    print("\n2. 推荐上海的景点：")
    print(recommend_attractions.invoke("上海"))

    print("\n3. 按类别推荐景点（北京-历史文化）：")
    print(get_attraction_by_category.invoke({"city": "北京", "category": "历史文化"}))


def test_budget_tools():
    """测试预算计算工具"""
    from tools.budget_tools import calculate_flight_budget, calculate_total_budget

    print("\n" + "="*80)
    print("测试预算计算工具")
    print("="*80)

    print("\n1. 计算往返机票预算（2人）：")
    print(calculate_flight_budget.invoke({
        "origin": "北京",
        "destination": "上海",
        "passengers": 2
    }))

    print("\n2. 计算旅行总预算（2人，3个景点）：")
    print(calculate_total_budget.invoke({
        "origin": "北京",
        "destination": "上海",
        "passengers": 2,
        "attraction_count": 3
    }))


def main():
    """运行所有测试"""
    print("\n" + "="*80)
    print("🧪 旅行智能体工具测试")
    print("="*80)

    try:
        test_weather_tools()
        test_flight_tools()
        test_attraction_tools()
        test_budget_tools()

        print("\n" + "="*80)
        print("✅ 所有测试完成！")
        print("="*80 + "\n")

    except Exception as e:
        print(f"\n❌ 测试失败：{str(e)}\n")


if __name__ == "__main__":
    main()
