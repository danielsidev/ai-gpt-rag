
from openai import OpenAI
import os

OPENAI_API_KEY =  os.getenv('OPENAI_API_KEY')

def connect_openai():
    client = OpenAI(api_key=OPENAI_API_KEY)
    return client