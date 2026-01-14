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

## How to Run Locally

### 1. Install Dependencies
```bash
pip install -r requirements.txt

2. Run the Agent
python main.py
## ✅ Architecture Explanation (IN `.md`)

```md
## Architecture Explanation

The AutoStream agent follows a state-driven conversational architecture.
Each user message is first processed by an intent detection module that
classifies the input into greeting, product inquiry, high-intent lead,
or gratitude.

For informational queries, the agent uses Retrieval-Augmented Generation (RAG).
Pricing and policy information is stored in a local Markdown knowledge base
and indexed using a FAISS vector store. Relevant documents are retrieved
and directly used in responses to avoid hallucinations.

When a high-intent user is detected, the agent enters a lead qualification
workflow where it collects the user’s name, email, and content platform.
Tool execution is strictly gated and triggered only after all required
inputs are validated.

Conversation state is maintained using an in-memory dictionary and is
reset after successful lead capture to prevent duplicate actions.

## WhatsApp Deployment (Conceptual)

To deploy this agent on WhatsApp:

1. WhatsApp Cloud API sends incoming messages to a webhook.
2. The webhook forwards messages to a backend service (e.g., FastAPI).
3. Each phone number maps to a persistent conversation state stored in Redis.
4. The agent processes messages using the same logic as the CLI version.
5. Responses are sent back to the user via the WhatsApp API.

Only the input/output interface changes; the core agent logic remains unchanged.

