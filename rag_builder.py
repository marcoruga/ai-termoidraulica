# rag_builder.py
# This module will be responsible for building and querying the RAG.

import os
import PyPDF2
from bs4 import BeautifulSoup
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def _load_pdfs(directory="pdf_documents/"):
    """Loads text from all PDF files in a directory."""
    documents = []
    if not os.path.exists(directory):
        print(f"Directory not found: {directory}")
        return documents
    for filename in os.listdir(directory):
        if filename.endswith(".pdf"):
            filepath = os.path.join(directory, filename)
            try:
                with open(filepath, 'rb') as file:
                    reader = PyPDF2.PdfReader(file)
                    text = ""
                    for page in reader.pages:
                        text += page.extract_text()
                    documents.append(text)
            except Exception as e:
                print(f"Error reading {filepath}: {e}")
    print(f"Loaded {len(documents)} documents from PDFs.")
    return documents

def _load_website(directory="website/"):
    """Loads text from all HTML files in a directory."""
    documents = []
    if not os.path.exists(directory):
        print(f"Directory not found: {directory}")
        return documents
    for filename in os.listdir(directory):
        if filename.endswith(".html"):
            filepath = os.path.join(directory, filename)
            try:
                with open(filepath, 'r', encoding='utf-8') as file:
                    soup = BeautifulSoup(file, 'html.parser')
                    documents.append(soup.get_text())
            except Exception as e:
                print(f"Error reading {filepath}: {e}")
    print(f"Loaded {len(documents)} documents from the website.")
    return documents

def _load_instructions(filepath="instructions.txt"):
    """Loads text from the instructions file."""
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return []
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            print("Loaded instructions file.")
            return [file.read()]
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
        return []

def build_knowledge_base():
    """
    Builds the knowledge base from all sources and creates a search index.
    Returns a dictionary containing the vectorizer and the document vectors.
    """
    print("Building knowledge base...")
    pdf_docs = _load_pdfs()
    web_docs = _load_website()
    instruction_docs = _load_instructions()

    all_documents = pdf_docs + web_docs + instruction_docs

    if not all_documents:
        print("No documents found to build the knowledge base.")
        return None

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(all_documents)

    knowledge_base = {
        'vectorizer': vectorizer,
        'matrix': tfidf_matrix,
        'documents': all_documents
    }
    print("Knowledge base built successfully.")
    return knowledge_base

def query_knowledge_base(knowledge_base, query, top_k=1):
    """
    Queries the knowledge base and returns the most relevant document.
    """
    if not knowledge_base:
        return "Knowledge base not initialized."

    query_vec = knowledge_base['vectorizer'].transform([query])
    cosine_similarities = cosine_similarity(query_vec, knowledge_base['matrix']).flatten()

    # Get the index of the most similar document
    most_similar_doc_index = cosine_similarities.argsort()[-1]

    # Return the most relevant document
    return knowledge_base['documents'][most_similar_doc_index]
