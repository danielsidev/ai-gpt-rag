## RAG with Open AI GPT,  Python and Pinecone

A example of how we can connect with open ai with python and how we can create embeddings and make RAG on Pinecone.

![OpenAI API](https://img.shields.io/badge/OpenAI-API-10a37f?style=for-the-badge&logo=openai&logoColor=white)
![Pinecone](https://img.shields.io/badge/Pinecone-Vector_DB-000000?style=for-the-badge&logoColor=white) <img src="https://s3.amazonaws.com/appforest_uf/f1679157815668x357855949495047500/io6cC6vZ_400x400.png" alt="Claude AI" width="28" height="28"/>
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)

### First, we need export our open ai api key ans pinecone api key as an environment variable

```
export OPENAI_API_KEY='my_open_ai_api_key'
export PINECONE_API_KEY='my_pinecone_api_key'

```
### Build your virtual enviroment*

```
python -m venv venv_rag && source venv_rag/bin/activate
```

### Load Dependecies from requirements.txt*

```
pip install -r requirements.txt

```


### How to use:

To execute the examples, execute:

```
python main.py

```
