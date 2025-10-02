## RAG with Open AI GPT,  Python and Pinecone

A example of how we can connect with open ai with python and how we can create embeddings and make RAG on Pinecone.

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
