# Llll_Agent

LangChain + LangGraph + LangFuse + LangSmith 脚手架项目

## 项目概述

这是一个基于 LangChain、LangGraph、LangFuse 和 LangSmith 的 AI Agent 开发脚手架项目，旨在提供一个快速启动和开发 AI 代理的完整框架。

## 技术栈

- **LangChain**: AI 应用开发框架
- **LangGraph**: 构建复杂、有状态的 AI 代理
- **LangFuse**: AI 应用的可观测性和评估平台
- **LangSmith**: LangChain 的开发者平台，用于调试、测试和监控

## 项目结构

```
Llll_Agent/
├── src/                    # 源代码目录
│   ├── agents/            # Agent 实现
│   ├── chains/            # LangChain 链
│   ├── graphs/            # LangGraph 图
│   ├── tools/             # 自定义工具
│   ├── memory/            # 记忆模块
│   └── utils/             # 工具函数
├── tests/                 # 测试文件
├── docs/                  # 文档
├── examples/              # 示例代码
├── config/                # 配置文件
├── requirements.txt       # Python 依赖
├── pyproject.toml         # Python 项目配置
└── .env.example          # 环境变量示例
```

## 快速开始

### 1. 环境设置

```bash
# 克隆项目
git clone https://github.com/zhelloworld123456/Llll_Agent.git
cd Llll_Agent

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate     # Windows

# 安装依赖
pip install -r requirements.txt
```

### 2. 配置环境变量

复制 `.env.example` 为 `.env` 并填写必要的 API 密钥：

```bash
cp .env.example .env
```

编辑 `.env` 文件，添加以下配置：

```
# OpenAI
OPENAI_API_KEY=your_openai_api_key_here

# LangSmith
LANGSMITH_API_KEY=your_langsmith_api_key_here
LANGSMITH_PROJECT=llll-agent
LANGSMITH_TRACING=true

# LangFuse
LANGFUSE_SECRET_KEY=your_langfuse_secret_key_here
LANGFUSE_PUBLIC_KEY=your_langfuse_public_key_here
LANGFUSE_HOST=https://cloud.langfuse.com
```

### 3. 运行示例

```bash
python examples/basic_agent.py
```

## 功能特性

- ✅ 模块化的 Agent 架构
- ✅ 基于 LangGraph 的状态管理
- ✅ 集成 LangFuse 进行可观测性追踪
- ✅ 使用 LangSmith 进行调试和评估
- ✅ 支持多种 LLM 提供商
- ✅ 可扩展的工具系统
- ✅ 持久化记忆存储

## 开发指南

### 创建新的 Agent

1. 在 `src/agents/` 目录下创建新的 Agent 类
2. 在 `src/tools/` 中添加必要的工具
3. 在 `src/graphs/` 中定义 Agent 的工作流图
4. 在 `examples/` 中添加使用示例

### 添加新的工具

1. 在 `src/tools/` 目录下创建工具类
2. 实现必要的工具函数
3. 在 Agent 中注册工具

## 部署

### 本地部署

```bash
# 安装依赖
pip install -r requirements.txt

# 运行应用
python src/main.py
```

### Docker 部署

```bash
# 构建镜像
docker build -t llll-agent .

# 运行容器
docker run -p 8000:8000 --env-file .env llll-agent
```

## 贡献指南

1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add some amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 开启 Pull Request

## 许可证

MIT License

## 联系方式

- 项目维护者: [zhelloworld123456](https://github.com/zhelloworld123456)
- 问题反馈: [Issues](https://github.com/zhelloworld123456/Llll_Agent/issues)