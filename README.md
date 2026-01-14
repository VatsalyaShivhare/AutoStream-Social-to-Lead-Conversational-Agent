# AutoStream – Social-to-Lead Conversational Agent

## Overview
This project implements a conversational AI agent for a fictional SaaS product called **AutoStream**, which provides automated video editing tools for content creators.

The agent is designed as a real-world **social-to-lead workflow**, not a simple chatbot. It understands user intent, answers product and pricing questions using a knowledge base, identifies high-intent users, and safely triggers backend lead capture actions.

---

## Key Capabilities
- Intent identification (Greeting, Product Inquiry, High-Intent Lead, Thanks)
- Retrieval-Augmented Generation (RAG) using a local knowledge base
- Multi-turn conversation memory
- Safe and gated lead capture tool execution
- Input validation and cancellation handling
- Clean conversational UX after task completion

---

## Tech Stack
- **Language:** Python 3.9+
- **Framework:** LangChain (lightweight usage)
- **Vector Store:** FAISS
- **Knowledge Base:** Local Markdown file
- **State Management:** In-memory Python dictionary
- **Interface:** Command Line Interface (CLI)

---

## Project Structure
```text
autostream-agent/
├── main.py
├── agent/
│   └── graph.py
├── llm/
│   ├── intent_router.py
│   └── rag.py
├── tools/
│   └── lead_capture.py
├── data/
│   └── knowledge_base.md
├── requirements.txt
└── README.md

