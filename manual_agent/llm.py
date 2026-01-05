"""
LLM 接口类
支持 OpenAI 兼容的 API（包括 DeepSeek）
"""

import os
import json
from typing import List, Dict, Optional
from openai import OpenAI


class LLM:
    """大语言模型接口类"""

    def __init__(self,
                 api_key: str = None,
                 base_url: str = "https://api.deepseek.com",
                 model: str = "deepseek-chat",
                 temperature: float = 0):
        """
        初始化 LLM

        Args:
            api_key: API 密钥
            base_url: API 基础 URL
            model: 模型名称
            temperature: 温度参数
        """
        self.api_key = api_key or os.environ.get("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("未找到 API Key，请设置 OPENAI_API_KEY 环境变量")

        self.client = OpenAI(
            api_key=self.api_key,
            base_url=base_url
        )
        self.model = model
        self.temperature = temperature

    def chat(self,
             messages: List[Dict[str, str]],
             tools: Optional[List[Dict]] = None,
             tool_choice: Optional[str] = None) -> Dict:
        """
        发送聊天请求

        Args:
            messages: 消息列表
            tools: 工具列表（用于函数调用）
            tool_choice: 工具选择策略

        Returns:
            API 响应
        """
        kwargs = {
            "model": self.model,
            "messages": messages,
            "temperature": self.temperature
        }

        # 如果有工具，添加到请求中
        if tools:
            kwargs["tools"] = tools
            if tool_choice:
                kwargs["tool_choice"] = tool_choice

        response = self.client.chat.completions.create(**kwargs)
        return response

    def get_response_text(self, response: Dict) -> str:
        """从响应中提取文本"""
        return response.choices[0].message.content

    def get_tool_calls(self, response: Dict) -> List:
        """从响应中提取工具调用"""
        message = response.choices[0].message
        return message.tool_calls if hasattr(message, 'tool_calls') and message.tool_calls else []
