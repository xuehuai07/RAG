import os
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableWithMessageHistory, RunnableLambda

from file_history_store import get_history
from vector_stores import VectorStoreService
from langchain_community.embeddings import DashScopeEmbeddings
import config_data as config
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.chat_models.tongyi import ChatTongyi





class RagService(object):
    def __init__(self):

        #向量存储器
        self.vector_service = VectorStoreService(
            embedding=DashScopeEmbeddings(model=config.embedding_model_name)
        )

        #提示词模板,接受多条信息
        self.prompt_template = ChatPromptTemplate.from_messages(
            [
                ("system","以我提供的已知参考资料为主，专业地回答用户问题。参考资料：{context}。"),
                ("system","并且我提供用户的对话历史记录，如下："),
                MessagesPlaceholder("history"),
                ("user","请回答用户提问：{input}")
            ]
        )

        #聊天模型
        self.chat_model = ChatTongyi(model=config.chat_model_name)

        #执行链
        self.chain = self.__get_chain()


    def __get_chain(self):
        #临时输出一下提示词
        def print_prompt(prompt):
            print("-"*20)
            print(prompt.to_string())
            print("-"*20)
            return prompt



        #获取最终的执行链
        #获取检索器
        retriever = self.vector_service.get_retriever()

        def format_document(docs:list[Document]):
            if not docs:
                return "无相关参考资料"

            formatter_str = ""
            for doc in docs:
                formatter_str += f"文档片段：{doc.page_content}\n文档元数据：{doc.metadata}\n\n"

            return formatter_str


        def format_for_retriever(value:dict) -> str:
            return value["input"]

        def format_for_prompt_template(value):
            new_value = {}
            new_value["input"] = value["input"]["input"]
            new_value["context"] = value["context"]
            new_value["history"] = value["input"]["history"]
            return new_value


        chain = (
            {
                "input":RunnablePassthrough(),
                "context":RunnableLambda(format_for_retriever) | retriever | format_document
            } | RunnableLambda(format_for_prompt_template) | self.prompt_template | print_prompt | self.chat_model | StrOutputParser()
        )

        #加强链，引入聊天历史记录
        conversion_chain = RunnableWithMessageHistory(
            chain,
            get_history,
            input_messages_key="input",
            history_messages_key="history"
        )


        return conversion_chain





if __name__ == '__main__':
    #固定格式，添加LangChain的配置，为当前程序配置所属的session_id
    session_config = {
        "configurable":{
            "session_id":"user_01"
        }
    }
    res = RagService().chain.invoke({"input":"我叫杨伟钊，身高175，给我尺码推荐"},session_config)
    print(res)


    # output_file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "result.txt")
    # with open(output_file_path, "w", encoding="utf-8") as f:
    #     f.write(res)
    #
    # print(f"结果已保存到：{output_file_path}")














