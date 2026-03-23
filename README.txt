基于RAG的垂直领域智能知识库问答系统       
项目介绍： 针对通用大模型在垂直领域（如企业内部文档、产品手册）存在“幻觉”和知识滞后的问题，设 
计并开发了一套端到端的RAG（检索增强生成）知识库问答系统。该系统支持非结构化文本数据的自动化 
入库、向量化索引及高精度的自然语言问答，有效降低了企业知识检索的门槛。 
项目亮点： 
RAG 核心架构设计与开发：基于 LangChain 框架构建完整的 RAG 流水线，实现了 Retrieval、 
Augmentation与 Generation的模块化解耦。  
成本优化与数据去重机制：设计并实现了基于 MD5 哈希算法 的文件去重中间件。在文档上传阶段 
自动计算指纹，避免重复文件消耗巨大的Embedding操作，降低了 API 调用成本并提升了入库效率。 
提示词工程与上下文管理：设计了一套包含 System Prompt（角色设定）和 Context Injection（知 
识注入）的提示。

安装必要库：
pip install langchain langchain-community langchain-ollama dashscope chromadb


运行前需要连接阿里云百炼
