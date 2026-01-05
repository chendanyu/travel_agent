"""
调试脚本 - 查看工具定义
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agent import Agent
from llm import LLM
from tools.weather_tools import query_weather
from tools.flight_tools import query_flights


def main():
    print("="*80)
    print("工具定义调试")
    print("="*80)

    # 创建一个临时智能体来查看工具定义
    tools = [query_weather, query_flights]

    # 使用假的 API key（不需要真正调用）
    llm = LLM(api_key="test")

    agent = Agent(llm=llm, tools=tools)

    print("\n生成的工具定义：\n")
    import json
    for tool_def in agent.tool_definitions:
        print(json.dumps(tool_def, indent=2, ensure_ascii=False))
        print("\n" + "-"*80 + "\n")


if __name__ == "__main__":
    main()
