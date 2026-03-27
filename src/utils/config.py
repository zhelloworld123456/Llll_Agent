"""
配置管理模块
"""
import os
from typing import Optional
from dotenv import load_dotenv
from pydantic import BaseSettings, Field


class Settings(BaseSettings):
    """应用配置"""
    
    # OpenAI 配置
    openai_api_key: str = Field(..., env="OPENAI_API_KEY")
    openai_base_url: Optional[str] = Field(None, env="OPENAI_BASE_URL")
    
    # Anthropic 配置
    anthropic_api_key: Optional[str] = Field(None, env="ANTHROPIC_API_KEY")
    
    # LangSmith 配置
    langsmith_api_key: str = Field(..., env="LANGSMITH_API_KEY")
    langsmith_project: str = Field("llll-agent", env="LANGSMITH_PROJECT")
    langsmith_tracing: bool = Field(True, env="LANGSMITH_TRACING")
    langsmith_endpoint: str = Field("https://api.smith.langchain.com", env="LANGSMITH_ENDPOINT")
    
    # LangFuse 配置
    langfuse_secret_key: str = Field(..., env="LANGFUSE_SECRET_KEY")
    langfuse_public_key: str = Field(..., env="LANGFUSE_PUBLIC_KEY")
    langfuse_host: str = Field("https://cloud.langfuse.com", env="LANGFUSE_HOST")
    
    # 向量数据库配置
    chroma_db_path: str = Field("./data/chroma_db", env="CHROMA_DB_PATH")
    faiss_index_path: str = Field("./data/faiss_index", env="FAISS_INDEX_PATH")
    
    # 应用配置
    app_port: int = Field(8000, env="APP_PORT")
    app_host: str = Field("0.0.0.0", env="APP_HOST")
    app_debug: bool = Field(False, env="APP_DEBUG")
    
    # 日志配置
    log_level: str = Field("INFO", env="LOG_LEVEL")
    log_file: str = Field("./logs/app.log", env="LOG_FILE")
    
    # 记忆配置
    memory_type: str = Field("chroma", env="MEMORY_TYPE")
    memory_max_tokens: int = Field(4000, env="MEMORY_MAX_TOKENS")
    
    # 代理配置
    agent_max_iterations: int = Field(10, env="AGENT_MAX_ITERATIONS")
    agent_timeout_seconds: int = Field(30, env="AGENT_TIMEOUT_SECONDS")
    
    # 工具配置
    web_search_enabled: bool = Field(True, env="WEB_SEARCH_ENABLED")
    web_search_max_results: int = Field(5, env="WEB_SEARCH_MAX_RESULTS")
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


def load_config() -> Settings:
    """加载配置"""
    # 加载环境变量
    load_dotenv()
    
    # 创建配置实例
    config = Settings()
    
    # 设置 LangSmith 环境变量
    os.environ["LANGCHAIN_TRACING_V2"] = "true"
    os.environ["LANGCHAIN_ENDPOINT"] = config.langsmith_endpoint
    os.environ["LANGCHAIN_API_KEY"] = config.langsmith_api_key
    os.environ["LANGCHAIN_PROJECT"] = config.langsmith_project
    
    return config


# 全局配置实例
config = load_config()