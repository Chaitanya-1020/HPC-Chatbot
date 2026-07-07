# from dotenv import load_dotenv

# from langchain_openai import OpenAIEmbeddings

# from config import EMBEDDING_MODEL

# load_dotenv()


# embeddings = OpenAIEmbeddings(

#     model=EMBEDDING_MODEL

# )
from dotenv import load_dotenv
import os

from langchain_openai import OpenAIEmbeddings



loaded = load_dotenv()

print("Dotenv loaded:", loaded)
print("API Key Exists:", bool(os.getenv("OPENAI_API_KEY")))



from config import EMBEDDING_MODEL



from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)

