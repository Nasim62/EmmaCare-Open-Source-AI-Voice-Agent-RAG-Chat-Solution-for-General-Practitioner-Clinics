# agent/ingest.py

from dotenv import load_dotenv
load_dotenv()  # still ok if you have other envs, but no OPENAI key needed here

import glob
import os
from sentence_transformers import SentenceTransformer
from langchain_community.vectorstores import FAISS

class HFEmbeddings:
    """
    A minimal wrapper so LangChain can call our SentenceTransformer.
    """
    def __init__(self, model_name: str):
        self.model = SentenceTransformer(model_name)

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        # returns List[embedding] for each document
        return self.model.encode(texts).tolist()

    def embed_query(self, query: str) -> list[float]:
        # returns a single embedding for the query string
        return self.model.encode([query])[0].tolist()

def load_local_docs(pattern: str) -> list[str]:
    """
    Load all .md or .txt files matching the glob pattern.
    """
    texts = []
    for path in glob.glob(pattern):
        with open(path, 'r', encoding='utf-8') as f:
            texts.append(f.read())
    return texts

if __name__ == "__main__":
    # 1) Grab your local docs
    docs = load_local_docs("./docs/*.md")  # assuming you've moved docs/ under agent/
    if not docs:
        raise RuntimeError("No docs found in ./docs/*.md — add at least one .md file!")

    # 2) Build embeddings & FAISS index
    hf = HFEmbeddings("all-MiniLM-L6-v2")
    faiss = FAISS.from_texts(docs, hf)

    # 3) Save into a folder called faiss_index_dir/
    faiss.save_local("faiss_index_dir")
    print("✅ FAISS index built and saved to ./faiss_index_dir/")
