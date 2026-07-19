# 🤖 FAQ Chatbot with Python & Streamlit

A simple AI-powered FAQ chatbot built with **Python** and **Streamlit**.  
The chatbot allows users to upload FAQ documents (`PDF`, `DOCX`, `TXT`), automatically extract question-answer pairs, and search for relevant answers using **Transformer-based semantic search**.

Instead of relying on exact keyword matching, this project uses a sentence embedding model to understand the meaning behind user questions.

---

## ✨ Features

- 📄 Upload FAQ documents:
  - PDF
  - DOCX
  - TXT

- 🔍 Automatic FAQ extraction:
  - Extract questions and answers from uploaded files
  - Store data as JSON

- 🧠 Semantic search using Transformer embeddings:
  - Uses `all-MiniLM-L6-v2`
  - Understands similar meanings, not just exact words

- 📚 FAQ management:
  - Replace existing FAQ database
  - Append new FAQ data
  - Automatically update duplicated questions

- 💬 Chat interface:
  - Simple Streamlit UI
  - Clear chat history

- ⚡ Lightweight:
  - Runs locally
  - CPU friendly
  - No external API required

---