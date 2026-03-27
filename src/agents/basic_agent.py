"""
基础 Agent 示例
"""
from typing import List, Dict, Any, Optional
from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.tools import Tool
from langchain.memory import ConversationBufferMemory

from ..utils.config import config
from ..utils.logger import logger


class BasicAgent:
    """基础 Agent 类"""
    
    def __init__(
        self,
        model_name: str = "gpt-3.5-turbo",
        temperature: float = 0.7,
        tools: Optional[List[Tool]] = None,
    ):
        """
        初始化基础 Agent
        
        Args:
            model_name: 模型名称
            temperature: 温度参数
            tools: 工具列表
        """
        self.model_name = model_name
        self.temperature = temperature
        self.tools = tools or []
        
        # 初始化 LLM
        self.llm = ChatOpenAI(
            model=model_name,
            temperature=temperature,
            api_key=config.openai_api_key,
            base_url=config.openai_base_url,
        )
        
        # 创建记忆
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
        )
        
        # 创建提示模板
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", "你是一个有帮助的 AI 助手。请使用提供的工具来回答问题。"),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ])
        
        # 创建 Agent
        self.agent = create_openai_tools_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=self.prompt,
        )
        
        # 创建 Agent 执行器
        self.agent_executor = AgentExecutor(
            agent=self.agent,
            tools=self.tools,
            memory=self.memory,
            verbose=True,
            max_iterations=config.agent_max_iterations,
            handle_parsing_errors=True,
        )
        
        logger.info(f"基础 Agent 初始化完成，使用模型: {model_name}")
    
    def run(self, input_text: str) -> Dict[str, Any]:
        """
        运行 Agent
        
        Args:
            input_text: 输入文本
        
        Returns:
            Agent 执行结果
        """
        logger.info(f"运行 Agent，输入: {input_text}")
        
        try:
            result = self.agent_executor.invoke({"input": input_text})
            logger.info(f"Agent 执行完成，输出: {result.get('output', '')}")
            return result
        except Exception as e:
            logger.error(f"Agent 执行失败: {str(e)}")
            return {"output": f"执行失败: {str(e)}", "error": str(e)}
    
    def add_tool(self, tool: Tool) -> None:
        """
        添加工具
        
        Args:
            tool: 要添加的工具
        """
        self.tools.append(tool)
        # 重新创建 Agent 以包含新工具
        self.agent = create_openai_tools_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=self.prompt,
        )
        self.agent_executor = AgentExecutor(
            agent=self.agent,
            tools=self.tools,
            memory=self.memory,
            verbose=True,
            max_iterations=config.agent_max_iterations,
            handle_parsing_errors=True,
        )
        logger.info(f"已添加工具: {tool.name}")
    
    def clear_memory(self) -> None:
        """清除记忆"""
        self.memory.clear()
        logger.info("已清除 Agent 记忆")


def create_basic_agent() -> BasicAgent:
    """
    创建基础 Agent 实例
    
    Returns:
        BasicAgent 实例
    """
    # 创建一些基础工具
    from langchain.tools import DuckDuckGoSearchRun
    
    search_tool = DuckDuckGoSearchRun(
        name="web_search",
        description="使用 DuckDuckGo 搜索网络信息"
    )
    
    # 创建 Agent
    agent = BasicAgent(
        model_name="gpt-3.5-turbo",
        temperature=0.7,
        tools=[search_tool],
    )
    
    return agent