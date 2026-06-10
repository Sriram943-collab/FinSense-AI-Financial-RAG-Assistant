# 📊 FinSense AI - Financial Intelligence Assistant using Advanced RAG

## 📌 Project Overview

FinSense AI is a Generative AI powered Financial Document Intelligence System that analyzes complex financial reports using Retrieval-Augmented Generation (RAG).

Financial documents such as annual reports, investor reports, and company statements usually contain hundreds of pages, making manual analysis time-consuming. This project allows users to upload financial PDFs and ask questions in natural language to receive accurate, context-aware financial insights.

Instead of depending only on the internal knowledge of Large Language Models (LLMs), FinSense AI retrieves information directly from uploaded documents and generates responses based on the available financial context.

---

# 🚀 Problem Statement

Traditional financial analysis requires manually reading large reports to identify:

- Business performance
- Revenue trends
- Financial risks
- Growth opportunities
- Strategic information

This process is slow, repetitive, and difficult when handling large documents.

The objective of this project is to build an AI assistant that can understand financial documents and provide reliable insights using Generative AI and RAG.

---

# 🎯 Business Objective

The main goal of FinSense AI is to:

- Reduce manual financial document analysis time
- Improve information retrieval from large reports
- Generate structured financial insights
- Reduce LLM hallucination using document-grounded responses
- Enable natural language interaction with financial data

---

# 🧠 How FinSense AI Works

The system follows an advanced RAG pipeline:

```text

Financial PDF

        ↓

Document Loading

        ↓

Text Cleaning & Preprocessing

        ↓

Document Chunking

        ↓

BGE Embedding Generation

        ↓

ChromaDB Vector Storage

        ↓

Semantic Retrieval

        ↓

Financial Expert Prompt

        ↓

Gemini Large Language Model

        ↓

Financial Analysis Response

```

---

# 🏗️ System Architecture

## 1. Document Processing

Financial PDFs are uploaded and processed using LangChain document loaders.

Steps:

- Extract text from PDFs
- Remove noisy and empty content
- Prepare text for retrieval

Implemented using:

- PyPDFLoader

---

## 2. Text Chunking

Large financial documents cannot be directly passed into an LLM.

The documents are split into smaller meaningful chunks using:

- Recursive Character Text Splitter

Benefits:

- Handles large PDFs
- Maintains context
- Improves retrieval accuracy

---

## 3. Embedding Generation

Each document chunk is converted into numerical vector representation using:

### Embedding Model

BAAI/bge-small-en-v1.5

Embeddings help the system understand semantic meaning instead of only matching keywords.

Example:

"Company challenges"

and

"Business risks"

can be identified as related concepts.

---

## 4. Vector Database

Vector storage is implemented using:

### ChromaDB

ChromaDB stores:

- Text chunks
- Embedding vectors
- Metadata

It enables fast similarity search when users ask questions.

---

# 🔍 Retrieval System

When a user enters a financial query:

1. User question is converted into an embedding
2. ChromaDB performs similarity search
3. Relevant financial document sections are retrieved
4. Retrieved context is provided to the LLM

This improves accuracy and reduces hallucination.

---

# 🤖 Large Language Model

The response generation is powered by:

### Gemini LLM

The LLM receives:

- Retrieved document context
- Financial analyst prompt
- User question

and generates structured responses.

Output format:

- Executive Summary
- Financial Insights
- Risk Analysis
- Growth Opportunities
- Final Recommendation

---

# 🦜 LangChain Implementation

LangChain is used to connect the complete RAG workflow.

Implemented components:

- Document Loaders
- Text Splitters
- Embedding Models
- Vector Database
- Retrievers
- Prompt Templates
- Retrieval Chains

---

# 📊 RAG Evaluation

The system was evaluated using RAGAS framework.

Evaluation Metrics:

## Faithfulness

Measures whether the generated answer is supported by retrieved context.

## Answer Relevancy

Checks whether the generated response correctly answers the user query.

## Context Precision

Measures quality of retrieved document chunks.

## Context Recall

Checks whether important information was successfully retrieved.

---

# 🖥️ Application Deployment

The project is deployed as an interactive web application.

Framework:

- Streamlit

Deployment Platform:

- Hugging Face Spaces

Users can:

1. Enter API key
2. Upload financial PDF documents
3. Process documents
4. Ask financial questions
5. Receive AI-generated financial analysis

---

# 🛠️ Technologies Used

## Programming Language

- Python

## Generative AI

- Gemini LLM

## Frameworks

- LangChain
- Streamlit

## Embeddings

- BAAI/bge-small-en-v1.5

## Vector Database

- ChromaDB

## Evaluation

- RAGAS

## Deployment

- Hugging Face Spaces

---

# 📌 Example Questions

Users can ask:

### Financial Performance

```
What is the company's revenue growth?
```

### Risk Analysis

```
What are the major risks mentioned in this annual report?
```

### Strategy Analysis

```
Explain the company's future growth opportunities.
```

### Summary

```
Summarize this financial report.
```

---

# 📈 Sample Output

The system generates:

- Company overview
- Financial highlights
- Risk factors
- Business opportunities
- Strategic recommendations

---

# 🔮 Future Improvements

Future enhancements include:

- Advanced table extraction from financial statements
- Multi-document comparison
- Agent-based financial analysis using LangGraph
- Real-time financial data integration
- Dashboard-based visualization

---

# 📌 Conclusion

FinSense AI demonstrates how Retrieval-Augmented Generation can improve financial document analysis by combining document retrieval with the reasoning capabilities of Large Language Models.

The system provides accurate, document-grounded financial insights while reducing manual effort and minimizing hallucinations.
