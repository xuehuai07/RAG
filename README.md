# 基于 RAG 的垂直领域智能知识库问答系统

针对通用大模型在垂直领域（如企业内部文档、产品手册）存在"幻觉"和知识滞后的问题，设计并开发了一套端到端的 RAG（检索增强生成）知识库问答系统。该系统支持非结构化文本数据的自动化入库、向量化索引及高精度的自然语言问答。

## 项目亮点

- **RAG 核心架构**：基于 LangChain 框架构建完整的 RAG 流水线，实现 Retrieval、Augmentation 与 Generation 的模块化解耦。
- **成本优化与数据去重**：基于 MD5 哈希算法的文件去重中间件，在文档上传阶段自动计算指纹，避免重复文件消耗 Embedding 费用。
- **提示词工程与上下文管理**：设计包含 System Prompt（角色设定）和 Context Injection（知识注入）的提示词模板，结合多轮对话历史增强回答准确性。

## 技术栈

| 组件 | 技术选型 |
|------|----------|
| LLM 服务 | 阿里云百炼（DashScope） |
| 嵌入模型 | text-embedding-v4 |
| 对话模型 | qwen3-max |
| 向量数据库 | Chroma |
| RAG 框架 | LangChain |
| Web 界面 | Streamlit |
| 会话存储 | 本地 JSON 文件 |

## 快速开始

### 安装依赖

```bash
pip install langchain langchain-community langchain-ollama dashscope chromadb
```

### 配置

在 [config_data.py](config_data.py) 中配置相关参数，包括模型名称、向量库路径、文本分割参数等。

### 运行

```bash
# 启动知识库上传服务
streamlit run app_file_uploader.py

# 启动问答服务
streamlit run app_qa.py
```

## 项目结构

```
├── rag.py                  # RAG 核心链，构建检索增强生成流水线
├── knowledge_base.py       # 知识库服务，文本分割、去重、向量化入库
├── vector_stores.py        # 向量存储封装，提供检索器
├── file_history_store.py   # 对话历史管理，基于文件的 JSON 存储
├── config_data.py          # 全局配置（模型、路径、分割参数等）
├── app_qa.py               # 问答 Web 界面（Streamlit）
├── app_file_uploader.py    # 知识库上传 Web 界面（Streamlit）
├── chroma_db/              # Chroma 向量数据库持久化目录
├── chat_history/           # 对话历史文件存储目录
├── data/                   # 知识库源数据
│   ├── 尺码推荐.txt
│   ├── 洗涤养护.txt
│   └── 颜色选择.txt
├── md5.text                # MD5 指纹记录文件
└── README.md
```

## 核心流程

1. **文档入库**：上传 TXT 文件 → MD5 去重检查 → 文本分割 → Embedding 向量化 → 存入 Chroma
2. **在线问答**：用户提问 → 向量检索相似文档 → 构建 Prompt（含上下文 + 历史记录）→ LLM 生成回答
