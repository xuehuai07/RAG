#相当于全局变量

md5_path = "./md5.text"



#Chroma
collection_name = 'rag'
persist_directory = './chroma_db'



#Spliter
chunk_size = 1000
chunk_overlap = 100
separators = ['\n\n','\n','.','!','?','，','。','！','？',' ','  ','']
max_split_char_number = 1000            #文本分割阈值



#相似度
similarity_threahold = 2        #相似度阈值




#模型选择
embedding_model_name = 'text-embedding-v4'
chat_model_name = 'qwen3-max'



#session_id
session_config = {
    "configurable": {
        "session_id": "root_01"
    }
}