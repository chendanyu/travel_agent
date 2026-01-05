"""
手工实现的智能体核心类
"""

import json
from typing import List, Dict, Optional
from llm import LLM
from base import Tool, ToolRegistry


class Agent:
    """智能体类"""

    def __init__(self,
                 llm: LLM,
                 tools: List[Tool],
                 system_prompt: str = None):
        """
        初始化智能体

        Args:
            llm: LLM 实例
            tools: 工具列表
            system_prompt: 系统提示词
        """
        self.llm = llm
        self.tools = {tool.name: tool for tool in tools}
        self.system_prompt = system_prompt or self._default_system_prompt()

        # 构建工具定义（用于 API 调用）
        self.tool_definitions = self._build_tool_definitions()

    def _default_system_prompt(self) -> str:
        """默认系统提示词"""
        tools_info = "\n".join([
            f"- {name}: {tool.description}"
            for name, tool in self.tools.items()
        ])

        return f"""你是一个专业的旅行助手，可以帮助用户查询天气、航班、景点推荐和预算计算。

你可以使用以下工具：
{tools_info}

请按照以下规则工作：
1. 理解用户的需求
2. 根据需求选择合适的工具
3. 调用工具获取结果
4. 基于工具结果给出友好的回复

重要提示：
- 如果用户询问不支持的城市，请礼貌告知目前仅支持北京和上海
- 调用工具时，确保参数正确
- 将工具返回的结果以用户友好的方式呈现"""

    def _build_tool_definitions(self) -> List[Dict]:
        """构建工具定义（用于 OpenAI API）"""
        import inspect

        definitions = []
        for tool in self.tools.values():
            # 获取函数签名
            sig = inspect.signature(tool.func)

            # 确定必需参数（没有默认值的参数）
            required_params = []
            for param_name, param in sig.parameters.items():
                if param_name == 'self':
                    continue
                if param.default == inspect.Parameter.empty:
                    required_params.append(param_name)

            definitions.append({
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description,
                    "parameters": {
                        "type": "object",
                        "properties": self._extract_tool_params(tool),
                        "required": required_params
                    }
                }
            })
        return definitions

    def _extract_tool_params(self, tool: Tool) -> Dict:
        """从工具函数中提取参数定义"""
        import inspect

        # 获取函数签名
        sig = inspect.signature(tool.func)
        parameters = {}

        for param_name, param in sig.parameters.items():
            # 跳过 self 参数
            if param_name == 'self':
                continue

            param_info = {
                "type": "string"
            }

            # 尝试从参数默认值推断类型
            if param.default != inspect.Parameter.empty:
                if isinstance(param.default, int):
                    param_info["type"] = "integer"
                elif isinstance(param.default, float):
                    param_info["type"] = "number"
                elif isinstance(param.default, bool):
                    param_info["type"] = "boolean"

            # 添加描述
            if param_name == 'city':
                param_info["description"] = "城市名称（北京或上海）"
            elif param_name == 'origin':
                param_info["description"] = "出发城市（北京或上海）"
            elif param_name == 'destination':
                param_info["description"] = "目的地城市（北京或上海）"
            elif param_name == 'passengers':
                param_info["type"] = "integer"
                param_info["description"] = "乘客人数"
            elif param_name == 'attraction_count':
                param_info["type"] = "integer"
                param_info["description"] = "景点数量"
            elif param_name == 'category':
                param_info["description"] = "景点类别（如：历史文化、自然风光、园林艺术等）"
            else:
                param_info["description"] = f"{param_name}参数"

            parameters[param_name] = param_info

        return parameters

    def run(self, user_input: str, max_iterations: int = 10) -> str:
        """
        运行智能体

        Args:
            user_input: 用户输入
            max_iterations: 最大迭代次数

        Returns:
            最终回复
        """
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": user_input}
        ]

        for iteration in range(max_iterations):
            # 调用 LLM
            response = self.llm.chat(messages, tools=self.tool_definitions)

            # 检查是否有工具调用
            tool_calls = self.llm.get_tool_calls(response)

            if not tool_calls:
                # 没有工具调用，返回最终回复
                return self.llm.get_response_text(response)

            # 执行工具调用
            for tool_call in tool_calls:
                tool_name = tool_call.function.name
                tool_args_str = tool_call.function.arguments

                try:
                    # 解析工具参数
                    tool_args = json.loads(tool_args_str)

                    # 执行工具
                    tool = self.tools.get(tool_name)
                    if not tool:
                        result = f"错误：未找到工具 {tool_name}"
                    else:
                        result = tool.invoke(**tool_args)

                    # 将工具调用和结果添加到消息历史
                    messages.append({
                        "role": "assistant",
                        "content": None,
                        "tool_calls": [tool_call.model_dump()]
                    })
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": str(result)
                    })

                except Exception as e:
                    # 工具执行出错
                    messages.append({
                        "role": "assistant",
                        "content": None,
                        "tool_calls": [tool_call.model_dump()]
                    })
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": f"工具执行失败：{str(e)}"
                    })

        # 达到最大迭代次数
        return "抱歉，处理您的请求时遇到了问题，请重新描述您的需求。"
