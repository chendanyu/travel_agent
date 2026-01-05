"""
手工实现的旅行智能体主程序
不依赖 LangChain 框架
"""

import os
import sys

# 添加当前目录到路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from llm import LLM
from agent import Agent
from tools.weather_tools import query_weather
from tools.flight_tools import query_flights, get_cheapest_flight
from tools.attraction_tools import recommend_attractions, get_attraction_by_category
from tools.budget_tools import calculate_flight_budget, calculate_total_budget


class TravelAgentCLI:
    """旅行智能体命令行界面"""

    def __init__(self, api_key: str = None):
        """初始化智能体"""
        # 初始化 LLM
        self.llm = LLM(
            api_key=api_key or os.environ.get("OPENAI_API_KEY"),
            base_url="https://api.deepseek.com",
            model="deepseek-chat",
            temperature=0
        )

        # 收集所有工具
        tools = [
            query_weather,
            query_flights,
            get_cheapest_flight,
            recommend_attractions,
            get_attraction_by_category,
            calculate_flight_budget,
            calculate_total_budget
        ]

        # 创建智能体
        self.agent = Agent(
            llm=self.llm,
            tools=tools,
            system_prompt=self._build_system_prompt()
        )

    def _build_system_prompt(self) -> str:
        """构建系统提示词"""
        return """你是一个专业的旅行助手，可以帮助用户查询天气、航班、景点推荐和预算计算。

你可以使用以下工具：
1. query_weather - 查询城市天气（支持北京、上海）
2. query_flights - 查询航班信息（北京-上海往返）
3. get_cheapest_flight - 获取最便宜的航班
4. recommend_attractions - 推荐城市景点
5. get_attraction_by_category - 按类别推荐景点
6. calculate_flight_budget - 计算机票预算
7. calculate_total_budget - 计算旅行总预算（机票+景点门票）

工作流程：
1. 理解用户的需求
2. 判断需要使用哪些工具
3. 按正确的顺序调用工具（注意：某些工具需要其他工具的结果作为参数）
4. 综合多个工具的结果，给出完整的建议

注意事项：
- 如果用户询问不支持的城市，请礼貌告知目前仅支持北京和上海
- 调用工具时确保参数类型正确（字符串用引号，数字不用）
- 将工具返回的结果以用户友好的方式呈现
- 对于复杂的旅行规划，应该主动查询多个维度的信息

请用友好、专业的方式回答用户的问题。"""

    def run(self):
        """运行交互式命令行界面"""
        print("\n" + "="*80)
        print("🌍 欢迎使用旅行智能体助手！（手工实现版本）")
        print("="*80)
        print("\n我可以帮您：")
        print("  🌤️  查询天气（北京、上海）")
        print("  ✈️  查询航班信息")
        print("  🏛️  推荐旅游景点")
        print("  💰  计算旅行预算")
        print("\n输入 'quit' 或 'exit' 退出程序")
        print("="*80 + "\n")

        while True:
            try:
                user_input = input("您：").strip()

                if not user_input:
                    continue

                if user_input.lower() in ['quit', 'exit', '退出', 'q']:
                    print("\n感谢使用旅行智能体，祝您旅途愉快！👋\n")
                    break

                print("\n正在处理您的请求...\n")
                response = self.agent.run(user_input)
                print(f"助手：{response}\n")

            except KeyboardInterrupt:
                print("\n\n感谢使用旅行智能体，祝您旅途愉快！👋\n")
                break
            except Exception as e:
                print(f"\n错误：{str(e)}\n")


def main():
    """主函数"""
    # 检查环境变量
    api_key = os.environ.get("OPENAI_API_KEY")

    if not api_key:
        print("\n⚠️  错误：未找到 OPENAI_API_KEY 环境变量")
        print("\n请先设置 DeepSeek API Key 为环境变量：")
        print("  - Windows (CMD): set OPENAI_API_KEY=your_deepseek_api_key")
        print("  - Windows (PowerShell): $env:OPENAI_API_KEY='your_deepseek_api_key'")
        print("  - Linux/Mac: export OPENAI_API_KEY='your_deepseek_api_key'")
        print("\n或者在代码中直接传入 API Key（不推荐）\n")
        return

    # 创建并运行智能体
    try:
        cli = TravelAgentCLI(api_key=api_key)
        cli.run()
    except Exception as e:
        print(f"\n启动智能体失败：{str(e)}\n")


if __name__ == "__main__":
    main()
