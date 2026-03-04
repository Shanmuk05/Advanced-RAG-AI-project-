# AI Engineer Trial By Fire – Solution

## Overview
This project implements a local Retrieval Augmented Generation (RAG) system that answers questions about company documentation.

## Architecture
Document → Chunking → Embeddings → Vector Database → Retrieval → Reranking → LLM → Answer

## Chunking Strategy
Chunk size: 600
Overlap: 120

## Embeddings
sentence-transformers/all-MiniLM-L6-v2

## Vector Database
ChromaDB

## Reranking
cross-encoder/ms-marco-MiniLM-L-6-v2

## LLM
Llama3 via Ollama (local inference)

## Future Improvements
Hybrid retrieval, streaming responses, and agentic workflows.