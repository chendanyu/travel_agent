"""
旅行智能体主程序
使用 LangChain 构建的旅行助手，支持天气查询、航班查询、景点推荐和预算计算
"""

import os
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain.tools import tool
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

# 导入自定义工具
from tools.weather_tools import query_weather
from tools.flight_tools import query_flights, get_cheapest_flight
from tools.attraction_tools import recommend_attractions, get_attraction_by_category
from tools.budget_tools import calculate_flight_budget, calculate_total_budget


class TravelAgent:
    """旅行智能体类"""

    def __init__(self, api_key: str = None, model: str = "deepseek-chat", base_url: str = "https://api.deepseek.com"):
        """
        初始化旅行智能体

        Args:
            api_key: DeepSeek API 密钥，如果不提供则从环境变量读取
            model: 使用的模型名称，默认为 deepseek-chat
            base_url: API 基础 URL，默认为 DeepSeek API 地址
        """
        # 设置 API key
        if api_key:
            os.environ["OPENAI_API_KEY"] = api_key
        elif "OPENAI_API_KEY" not in os.environ:
            raise ValueError("请提供 OPENAI_API_KEY 环境变量或通过参数传入")

        # 初始化 LLM（使用 DeepSeek API）
        self.llm = ChatOpenAI(
            model=model,
            temperature=0,
            api_key=os.environ.get("OPENAI_API_KEY"),
            base_url=base_url
        )

        # 配置工具列表
        self.tools = [
            query_weather,
            query_flights,
            get_cheapest_flight,
            recommend_attractions,
            get_attraction_by_category,
            calculate_flight_budget,
            calculate_total_budget
        ]

        # 创建提示词模板
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", """你是一个专业的旅行助手，可以帮助用户查询天气、航班、景点推荐和预算计算。

你可以使用以下工具：
1. query_weather - 查询城市天气（支持北京、上海）
2. query_flights - 查询航班信息
3. get_cheapest_flight - 获取最便宜航班
4. recommend_attractions - 推荐城市景点
5. get_attraction_by_category - 按类别推荐景点
6. calculate_flight_budget - 计算机票预算
7. calculate_total_budget - 计算旅行总预算

请用友好、专业的方式回答用户的问题。如果用户询问不支持的城市，请礼貌告知目前仅支持北京和上海。
"""),
            ("placeholder", "{chat_history}"),
            ("human", "{input}"),
            ("placeholder", "{agent_scratchpad}"),
        ])

        # 创建 Agent
        self.agent = create_tool_calling_agent(self.llm, self.tools, self.prompt)

        # 创建 AgentExecutor
        self.agent_executor = AgentExecutor(
            agent=self.agent,
            tools=self.tools,
            verbose=True,
            handle_parsing_errors=True,
            max_iterations=10
        )

    def chat(self, user_input: str) -> str:
        """
        与智能体对话

        Args:
            user_input: 用户输入

        Returns:
            智能体回复
        """
        try:
            response = self.agent_executor.invoke({"input": user_input})
            return response["output"]
        except Exception as e:
            return f"抱歉，处理您的请求时出现错误：{str(e)}"

    def run_interactive(self):
        """运行交互式命令行界面"""
        print("\n" + "="*80)
        print("🌍 欢迎使用旅行智能体助手！")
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

                response = self.chat(user_input)
                print(f"\n助手：{response}\n")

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
        agent = TravelAgent(api_key=api_key)
        agent.run_interactive()
    except Exception as e:
        print(f"\n启动智能体失败：{str(e)}\n")


if __name__ == "__main__":
    main()
