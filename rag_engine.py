import json
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain.prompts import PromptTemplate
from langchain.chains import RetrievalQA
import os
import re

class SchemeRAG:
    def __init__(self, data_path="data/schemes.json"):
        self.data_path = data_path
        self.schemes = self._load_data()
        
        # We use Gemini for embeddings as well
        self.embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
        
        # The LLM model
        self.llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.2)
        
        self.vectorstore = self._build_vectorstore()
        self.qa_chain = self._build_chain()

    def _load_data(self):
        with open(self.data_path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def _build_vectorstore(self):
        docs = []
        for s in self.schemes:
            # We want to embed a rich text representation of each scheme
            content = f"Scheme Name: {s['name']}\n"
            content += f"Description: {s['description']}\n"
            
            elig = s['eligibility']
            content += f"Target Group: {', '.join(elig['target_group'])}\n"
            content += f"Age Requirement: {elig['age_min']} to {elig['age_max']} years\n"
            content += f"Gender: {', '.join(elig['gender'])}\n"
            content += f"Other Conditions: {elig['conditions']}\n"
            content += f"Benefits: {s['benefits']}\n"
            content += f"Required Documents: {', '.join(s['documents_required'])}\n"
            
            docs.append(Document(page_content=content, metadata={"scheme_id": s["scheme_id"]}))
            
        return FAISS.from_documents(docs, self.embeddings)

    def _build_chain(self):
        # We define a custom prompt to keep answers concise, focused, and multilingual capable.
        prompt_template = """
You are a helpful government welfare scheme assistant for rural citizens in India.
Use the following pieces of context to answer the user's question and determine which schemes they are eligible for.
If you don't know the answer or if the user is not eligible for anything in the context, just say so truthfully. Do NOT hallucinate schemes.
Always respond in the same language the user asked in (e.g., if they ask in Hindi, reply in Hindi. If they mix Hindi and English, reply clearly).
Keep answers short and easy to understand for someone with low literacy. Use simple words.
Provide a clear checklist of documents required for any recommended scheme.

Context:
{context}

Question/User Profile:
{question}

Answer:"""
        prompt = PromptTemplate(template=prompt_template, input_variables=["context", "question"])
        
        qa = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.vectorstore.as_retriever(search_kwargs={"k": 3}),
            chain_type_kwargs={"prompt": prompt}
        )
        return qa

    def query(self, user_profile_text):
        """
        Pass a text block summarizing the user's age, gender, occupation, etc.
        """
        return self.qa_chain.invoke(user_profile_text)["result"]

if __name__ == "__main__":
    # Simple local test if GEMINI_API_KEY is set
    if "GEMINI_API_KEY" in os.environ:
        rag = SchemeRAG()
        res = rag.query("I am a 30 year old female farmer with low income. What schemes can I get? Please reply in Hindi.")
        print(res)
    else:
        print("GEMINI_API_KEY not set. Cannot test RAG.")
