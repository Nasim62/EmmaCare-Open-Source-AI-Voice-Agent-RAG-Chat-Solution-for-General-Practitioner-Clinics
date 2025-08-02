# agent/app.py

# Load environment variables from .env
from dotenv import load_dotenv
load_dotenv()

import os
from fastapi import FastAPI, Body

# Voice utilities
from voice_stt import listen_with_vosk
from voice_tts import speak_with_pyttsx3

# FAISS for vector search and sentence-transformers for embeddings
from langchain_community.vectorstores import FAISS
from sentence_transformers import SentenceTransformer

# Prompt framework and text-generation pipeline
from langchain.prompts import PromptTemplate
from transformers import pipeline

class HFEmbeddings:
    """
    Wrapper for sentence-transformers to satisfy LangChain FAISS.
    Implements embed_documents, embed_query, and __call__ for query embeddings.
    """
    def __init__(self, model_name: str):
        self.model = SentenceTransformer(model_name)

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return self.model.encode(texts).tolist()

    def embed_query(self, query: str) -> list[float]:
        return self.model.encode([query])[0].tolist()

    def __call__(self, query: str) -> list[float]:
        return self.embed_query(query)

# Initialize FastAPI
app = FastAPI()

# Initialize embeddings & load FAISS index
hf_embeddings = HFEmbeddings("all-MiniLM-L6-v2")
faiss = FAISS.load_local(
    os.getenv("FAISS_INDEX_PATH", "./faiss_index_dir"),
    hf_embeddings,
    allow_dangerous_deserialization=True
)

# Initialize text-generation pipeline (CPU-only)
generator = pipeline(
    "text-generation",
    model="gpt2",
    device=-1
)

# Define the RAG prompt template
PROMPT = PromptTemplate.from_template(
    """
You are EMMA, an AI medical receptionist. Use only these facts:
{context}

Patient: {query}
EMMA:"""
)

@app.post("/rag")
async def rag(query: str = Body(..., embed=True)):
    """
    Accepts JSON {"query": "<text>"} and returns {"answer": "<response>"}
    """
    # 1. Retrieve relevant docs
    docs = faiss.similarity_search(query, k=5)
    context = "\n\n".join([d.page_content for d in docs])
    # 2. Build prompt and generate reply
    prompt = PROMPT.format(context=context, query=query)
    out = generator(prompt, max_length=len(prompt.split()) + 100, do_sample=False)
    generated = out[0]["generated_text"]
    answer = generated[len(prompt):].strip()
    return {"answer": answer}

@app.post("/voice-chat")
async def voice_chat():
    # 1. Listen to user via Vosk
    user_text = listen_with_vosk(os.getenv("VOSK_MODEL_PATH"))
    # 2. Query RAG endpoint logic
    rag_resp = await rag(user_text)
    # 3. Speak back using pyttsx3
    speak_with_pyttsx3(rag_resp["answer"])
    return {"transcript": user_text, "response": rag_resp["answer"]}

