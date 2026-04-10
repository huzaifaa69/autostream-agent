\# AutoStream AI Agent

\### Social-to-Lead Agentic Workflow — ServiceHive / Inflx Assignment



> A LangGraph-powered conversational AI agent that answers product questions, detects high-intent users, and captures leads — built for AutoStream, a fictional SaaS video editing platform.



\---



\## ✨ Features



| Capability | Implementation |

|---|---|

| Intent Detection | LLM classifier node (greeting / product\_inquiry / high\_intent) |

| RAG Knowledge Base | Local JSON injected as system-prompt context |

| Lead Collection | Multi-turn field extraction with regex parsing |

| Tool Execution | mock\_lead\_capture() triggered only when all 3 fields are present |

| Memory | Full conversation history via LangGraph add\_messages reducer |



\---



\## 🗂️ Project Structure



&#x20;   autostream-agent/

&#x20;   ├── main.py                          # CLI entrypoint

&#x20;   ├── requirements.txt

&#x20;   ├── README.md

&#x20;   ├── .env.example                     # Safe API key template

&#x20;   ├── knowledge\_base/

&#x20;   │   └── autostream\_kb.json           # Pricing, features, policies

&#x20;   ├── agent/

&#x20;   │   ├── graph.py                     # LangGraph nodes + edges

&#x20;   │   ├── rag.py                       # Knowledge base loader

&#x20;   │   └── state.py                     # AgentState TypedDict

&#x20;   └── tools/

&#x20;       └── lead\_capture.py              # mock\_lead\_capture() tool



\---



\## 🚀 How to Run Locally



\### 1. Clone the repo

&#x20;   git clone https://github.com/huzaifaa69/autostream-agent.git

&#x20;   cd autostream-agent



\### 2. Install dependencies

&#x20;   python -m pip install -r requirements.txt



\### 3. Get a free Gemini API key

Visit https://aistudio.google.com/app/apikey and create a free key.



\### 4. Create a .env file

&#x20;   GOOGLE\_API\_KEY=your-gemini-key-here



\### 5. Run the agent

&#x20;   python main.py



\---



\## 💬 Example Session



&#x20;   AutoStream: Hey there! Welcome to AutoStream — your AI-powered video editing partner.



&#x20;   You: Hi! What plans do you offer?

&#x20;   AutoStream: We have two plans:

&#x20;     Basic  — $29/month  — 10 videos/month, 720p resolution

&#x20;     Pro    — $79/month  — Unlimited videos, 4K, AI captions, 24/7 support



&#x20;   You: I want to try Pro for my YouTube channel!

&#x20;   AutoStream: Could you share your full name?



&#x20;   You: I am Ravi Sharma

&#x20;   AutoStream: Thanks Ravi! What is your email address?



&#x20;   You: ravi@example.com

&#x20;   AutoStream: Which creator platform do you use?



&#x20;   You: YouTube

&#x20;   AutoStream: You are all set Ravi! We will reach out to ravi@example.com shortly!



&#x20;   ✅ Lead captured successfully!



\---



\## 🏗️ Architecture Explanation



\### Why LangGraph?



LangGraph was chosen over AutoGen because it provides explicit, auditable

state machines — each step in the conversation is a named node with clear

inputs and outputs. This is critical for a lead-capture workflow where the

sequence of actions must be deterministic and traceable. AutoGen's

multi-agent model adds unnecessary complexity for a single-agent linear flow.



\### How the Graph Works



The agent runs as a directed graph with four nodes:



1\. intent\_classifier

&#x20;  Every user message enters here. Gemini classifies intent into

&#x20;  greeting, product\_inquiry, or high\_intent.



2\. responder

&#x20;  For greetings and product questions, the full conversation history

&#x20;  plus RAG knowledge base is sent to the LLM which generates an

&#x20;  accurate grounded reply.



3\. lead\_collector

&#x20;  Triggered on high\_intent. Extracts name, email, and platform from

&#x20;  user messages using regex, then asks for missing fields one at a time.



4\. lead\_executor

&#x20;  Fires only once all three fields are confirmed. Calls

&#x20;  mock\_lead\_capture() and sends a confirmation message.



State is managed via LangGraph's AgentState TypedDict which carries the

full message history via the add\_messages reducer, current intent,

collected lead fields, and flags like collecting\_lead and lead\_captured.

This persists across all turns without any external memory store.



\---



\## 📱 WhatsApp Deployment via Webhooks



To deploy on WhatsApp, use the WhatsApp Business API via Meta with a

webhook-based architecture.



&#x20;   WhatsApp User

&#x20;        |

&#x20;   WhatsApp Business API (Meta Cloud)

&#x20;        |

&#x20;   FastAPI Webhook Server

&#x20;        |

&#x20;        ├── Parse incoming message

&#x20;        ├── Load session state from Redis (keyed by phone number)

&#x20;        ├── Run GRAPH.invoke(state)

&#x20;        ├── Save updated state back to Redis

&#x20;        └── POST reply to WhatsApp Send Message API

&#x20;        |

&#x20;   WhatsApp User sees the reply



\### Key Steps



1\. Register a webhook in the Meta Developer Console

2\. Handle GET /webhook for the verification challenge

3\. Handle POST /webhook for incoming messages

4\. Store session state in Redis using phone number as the key

5\. Send replies via the WhatsApp Cloud API



\---



\## 🛠️ Tech Stack



\- Python 3.11

\- LangGraph — agent orchestration and state management

\- LangChain Google GenAI — Gemini LLM integration

\- Gemini 1.5 Flash — fast, free-tier LLM via Google AI Studio

\- Local JSON — RAG knowledge base (no vector DB needed)



\---



\## 📋 Evaluation Checklist



\- ✅ Intent detection (greeting, product\_inquiry, high\_intent)

\- ✅ RAG from local knowledge base

\- ✅ Multi-turn memory across 5-6 turns

\- ✅ Lead collection one field at a time

\- ✅ Tool execution only after all fields collected

\- ✅ Clean modular code structure

\- ✅ WhatsApp deployment plan documented

\- ✅ requirements.txt included



\---



\## 📄 License



MIT — free to use and modify.

