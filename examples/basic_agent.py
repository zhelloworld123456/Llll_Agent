"""
基础 Agent 示例
"""
import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.agents.basic_agent import create_basic_agent


def main():
    """主函数"""
    print("=" * 50)
    print("Llll_Agent - 基础 Agent 示例")
    print("=" * 50)
    
    # 创建 Agent
    print("正在创建 Agent...")
    agent = create_basic_agent()
    
    # 示例对话
    examples = [
        "你好，请介绍一下你自己",
        "今天的天气怎么样？",
        "什么是 LangChain？",
        "谢谢你的帮助，再见！",
    ]
    
    for example in examples:
        print(f"\n[用户]: {example}")
        result = agent.run(example)
        print(f"[Agent]: {result.get('output', '')}")
    
    print("\n" + "=" * 50)
    print("示例运行完成！")
    print("=" * 50)


if __name__ == "__main__":
    main()