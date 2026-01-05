# LangChain 版本 vs 手工实现版本对比

## 项目对比

### LangChain 版本（travel_agent/）
- 位置：`langchain_agent`
- 依赖：LangChain 框架 + OpenAI SDK
- 适合：快速开发、学习 LangChain 使用

### 手工实现版本（manual_agent/）
- 位置：`manual_agent`
- 依赖：仅 OpenAI SDK
- 适合：理解原理、完全自定义控制

## 文件对比

| 功能 | LangChain 版本 | 手工实现版本 |
|------|---------------|-------------|
| 工具定义 | `tools/*.py` | `tools/*.py`（相同） |
| 智能体 | `travel_agent.py` | `agent.py` |
| LLM 封装 | LangChain 内置 | `llm.py` |
| 工具注册 | LangChain 自动 | `base.py` |
| 主程序 | `travel_agent.py` | `main.py` |

## 代码对比

### 1. 初始化 LLM

**LangChain 版本：**
```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="deepseek-chat",
    api_key=api_key,
    base_url="https://api.deepseek.com"
)
```

**手工实现版本：**
```python
from llm import LLM

llm = LLM(
    api_key=api_key,
    base_url="https://api.deepseek.com",
    model="deepseek-chat"
)
```

### 2. 定义工具

**LangChain 版本：**
```python
from langchain.tools import tool

@tool
def query_weather(city: str) -> str:
    """查询天气"""
    # 实现...
    return result
```

**手工实现版本：**
```python
from base import tool

@tool(name="query_weather", description="查询天气信息")
def query_weather(city: str) -> str:
    """查询天气"""
    # 实现...
    return result
```

### 3. 创建智能体

**LangChain 版本：**
```python
from langchain.agents import create_tool_calling_agent, AgentExecutor

agent = create_tool_calling_agent(llm, tools, prompt)
executor = AgentExecutor(agent=agent, tools=tools)
response = executor.invoke({"input": user_input})
```

**手工实现版本：**
```python
from agent import Agent

agent = Agent(llm=llm, tools=tools, system_prompt=prompt)
response = agent.run(user_input)
```

## 功能对比

| 功能 | LangChain | 手工实现 |
|------|----------|---------|
| 天气查询 | ✅ | ✅ |
| 航班查询 | ✅ | ✅ |
| 景点推荐 | ✅ | ✅ |
| 预算计算 | ✅ | ✅ |
| 函数调用 | ✅ 自动 | ✅ 手动实现 |
| 错误处理 | ✅ 框架处理 | ✅ 自定义 |
| 扩展性 | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| 学习价值 | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |

## 使用方法

### LangChain 版本

```bash
cd F:/travel_agent
pip install -r requirements.txt
set OPENAI_API_KEY=your_key
python travel_agent.py
```

### 手工实现版本

```bash
cd F:/travel_agent/manual_agent
pip install -r requirements.txt
set OPENAI_API_KEY=your_key
python main.py
```

## 核心原理（手工实现版本）

```
┌─────────────────────────────────────────┐
│  用户输入: "帮我查北京去上海的航班"      │
└──────────────┬──────────────────────────┘
               ↓
┌─────────────────────────────────────────┐
│  LLM 分析                               │
│  - 识别意图：查询航班                   │
│  - 选择工具：query_flights              │
│  - 提取参数：origin="北京", dest="上海" │
└──────────────┬──────────────────────────┘
               ↓
┌─────────────────────────────────────────┐
│  工具调用                               │
│  query_flights(origin="北京",           │
│                destination="上海")       │
└──────────────┬──────────────────────────┘
               ↓
┌─────────────────────────────────────────┐
│  工具执行返回                           │
│  - 航班信息                             │
│  - 价格、时间等                         │
└──────────────┬──────────────────────────┘
               ↓
┌─────────────────────────────────────────┐
│  LLM 生成最终回复                       │
│  "为您找到以下航班信息..."              │
└──────────────┬──────────────────────────┘
               ↓
┌─────────────────────────────────────────┐
│  返回给用户                             │
└─────────────────────────────────────────┘
```

## 优缺点总结

### LangChain 版本
**优点：**
- 快速开发，代码简洁
- 社区支持，文档完善
- 内置多种工具和集成
- 自动处理很多细节

**缺点：**
- 依赖框架，定制受限
- 抽象层多，调试困难
- 理解原理需要深入框架

### 手工实现版本
**优点：**
- 完全掌控，自由定制
- 深入理解原理
- 轻量级，依赖少
- 适合学习和研究

**缺点：**
- 开发时间长，代码多
- 需要处理更多细节
- 缺少现成的工具生态

## 建议

1. **初学者**：先学习手工实现版本，理解核心原理
2. **快速开发**：使用 LangChain 版本，提高效率
3. **深度定制**：参考手工实现，打造自己的智能体框架
4. **生产环境**：根据需求选择，LangChain 更稳定

## 扩展建议

两个版本都可以继续扩展：
- 添加数据库支持
- 增加记忆功能
- 实现多智能体协作
- 添加流式输出
- 支持更多城市和数据源
