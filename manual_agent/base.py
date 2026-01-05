"""
手工实现的智能体基础类
"""


class Tool:
    """工具类"""

    def __init__(self, func, name: str = None, description: str = None):
        """
        初始化工具

        Args:
            func: 工具函数
            name: 工具名称
            description: 工具描述
        """
        self.func = func
        self.name = name or func.__name__
        self.description = description or func.__doc__ or "No description"

    def invoke(self, **kwargs):
        """调用工具"""
        try:
            result = self.func(**kwargs)
            return result
        except Exception as e:
            return f"工具执行出错：{str(e)}"

    def __call__(self, **kwargs):
        """支持函数式调用"""
        return self.invoke(**kwargs)


def tool(name: str = None, description: str = None):
    """
    工具装饰器

    Usage:
        @tool(name="my_tool", description="This is my tool")
        def my_function(param1: str) -> str:
            return f"Result: {param1}"
    """
    def decorator(func):
        return Tool(func, name=name, description=description)
    return decorator


class ToolRegistry:
    """工具注册表"""

    def __init__(self):
        self.tools = {}

    def register(self, tool: Tool):
        """注册工具"""
        self.tools[tool.name] = tool

    def get_tool(self, name: str) -> Tool:
        """获取工具"""
        return self.tools.get(name)

    def get_all_tools(self) -> list:
        """获取所有工具"""
        return list(self.tools.values())

    def get_tool_names(self) -> list:
        """获取所有工具名称"""
        return list(self.tools.keys())

    def get_tools_info(self) -> str:
        """获取所有工具信息（用于提示词）"""
        info = []
        for i, tool in enumerate(self.tools.values(), 1):
            info.append(f"{i}. {tool.name}: {tool.description}")
        return "\n".join(info)


# 全局工具注册表
registry = ToolRegistry()
