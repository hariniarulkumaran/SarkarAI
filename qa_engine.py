import os
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import CharacterTextSplitter
from langchain_groq import ChatGroq
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
from deep_translator import GoogleTranslator
from langdetect import detect

# ✅ Set your Groq API key
groq_api_key = os.getenv("GROQ_API_KEY")

# ✅ Load your PDF document
loader = PyPDFLoader("schemes.pdf")
docs = loader.load()

# ✅ Split text into manageable chunks
text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
chunks = text_splitter.split_documents(docs)

# ✅ Generate embeddings
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# ✅ Create FAISS vectorstore
vectorstore = FAISS.from_documents(chunks, embeddings)

# ✅ Function to detect and translate if needed, then get the answer
def get_answer(question):
    try:
        # Detect language
        lang = detect(question)
        
        # Translate if not English
        if lang != "en":
            question = GoogleTranslator(source='auto', target='en').translate(question)

        # Use ChatGroq to answer the question
        retriever = vectorstore.as_retriever()
        llm = ChatGroq(
            groq_api_key=groq_api_key,
            model_name="llama3-70b-8192"
        )
        qa_chain = RetrievalQA.from_chain_type(
            llm=llm,
            retriever=retriever,
            return_source_documents=False
        )
        return qa_chain.run(question)

    except Exception as e:
        return f"❌ Error occurred: {str(e)}"
