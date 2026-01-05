"""
测试手工实现的智能体
"""

import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from llm import LLM
from agent import Agent
from tools.weather_tools import query_weather
from tools.flight_tools import query_flights
from tools.attraction_tools import recommend_attractions


def test_tools():
    """测试工具函数"""
    print("="*80)
    print("测试工具函数")
    print("="*80)

    print("\n1. 测试天气查询：")
    result = query_weather.invoke(city="北京")
    print(result)
        
    print("\n2. 测试航班查询：")
    result = query_flights.invoke(origin="北京", destination="上海")
    print(result)

    print("\n3. 测试景点推荐：")
    result = recommend_attractions.invoke(city="上海")
    print(result)
    


def test_agent():
    """测试智能体"""
    print("\n" + "="*80)
    print("测试智能体")
    print("="*80)

    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("\n⚠️  跳过智能体测试：未设置 OPENAI_API_KEY")
        return

    try:
        # 初始化 LLM
        llm = LLM(api_key=api_key)

        # 创建智能体
        agent = Agent(
            llm=llm,
            tools=[query_weather, query_flights, recommend_attractions]
        )

        # 测试问题
        test_queries = [
            "帮我查一下北京的天气",
            "我想从北京去上海，有哪些航班？"
        ]

        for query in test_queries:
            print(f"\n用户：{query}")
            response = agent.run(query)
            print(f"助手：{response}")

    except Exception as e:
        print(f"\n❌ 智能体测试失败：{str(e)}")


def main():
    """主测试函数"""
    print("\n" + "="*80)
    print("🧪 手工实现智能体测试")
    print("="*80)

    try:
        # 测试工具
        test_tools()

        # 测试智能体（需要 API Key）
        test_agent()

        print("\n" + "="*80)
        print("✅ 测试完成！")
        print("="*80 + "\n")

    except Exception as e:
        print(f"\n❌ 测试失败：{str(e)}\n")


if __name__ == "__main__":
    main()
