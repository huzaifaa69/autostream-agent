\# AutoStream AI Agent

Social-to-Lead Agentic Workflow — ServiceHive / Inflx Assignment



A LangGraph-powered conversational AI agent that answers product questions,

detects high-intent users, and captures leads for AutoStream, a fictional

SaaS video editing platform.



\---



\## Features



\- Intent Detection: LLM classifier (greeting / product\_inquiry / high\_intent)

\- RAG Knowledge Base: Local JSON injected as system-prompt context

\- Lead Collection: Multi-turn field extraction with regex parsing

\- Tool Execution: mock\_lead\_capture() triggered only when all 3 fields are present

\- Memory: Full conversation history via LangGraph add\_messages reducer



\---



\## Project Structure



autostream-agent/

├── main.py

├── requirements.txt

├── README.md

├── .env.example

├── knowledge\_base/

│   └── autostream\_kb.json

├── agent/

│   ├── graph.py

│   ├── rag.py

│   └── state.py

└── tools/

&#x20;   └── lead\_capture.py



\---



\## How to Run Locally



1\. Clone the repo

&#x20;  git clone https://github.com/huzaifaa69/autostream-agent.git

&#x20;  cd autostream-agent



2\. Install dependencies

&#x20;  python -m pip install -r requirements.txt



3\. Get a free Gemini API key at https://aistudio.google.com/app/apikey



4\. Create a .env file in the project folder:

&#x20;  GOOGLE\_API\_KEY=your-gemini-key-here



5\. Run the agent

&#x20;  python main.py



\---



\## Example Session



AutoStream: Hey there! Welcome to AutoStream — your AI-powered video editing partner.



You: Hi! What plans do you offer?

AutoStream: We have two plans:

&#x20; - Basic: $29/month — 10 videos/month, 720p resolution

&#x20; - Pro: $79/month — Unlimited videos, 4K, AI captions, 24/7 support



You: I want to try Pro for my YouTube channel!

AutoStream: Could you share your full name?



You: I'm Ravi Sharma

AutoStream: Thanks Ravi! What is your email address?



You: ravi@example.com

AutoStream: Which creator platform do you use? (YouTube, Instagram, TikTok...)



You: YouTube

AutoStream: You are all set Ravi! We will reach out to ravi@example.com shortly. Welcome to AutoStream!



Lead captured successfully!



\---



\## Architecture Explanation



\### Why LangGraph?



LangGraph was chosen over AutoGen because it provides explicit, auditable

state machines where each step in the conversation is a named node with

clear inputs and outputs. This is critical for a lead-capture workflow

where the sequence of actions must be deterministic and traceable.

AutoGen's multi-agent model adds unnecessary complexity for a

single-agent linear flow.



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

&#x20;  user messages using regex, then asks for any missing fields one at a time.



4\. lead\_executor

&#x20;  Fires only once all three lead fields are confirmed. Calls

&#x20;  mock\_lead\_capture() and sends a confirmation message.



State is managed via LangGraph's AgentState TypedDict which carries the

full message history via the add\_messages reducer, current intent,

collected lead fields, and flags like collecting\_lead and lead\_captured.

This persists across all turns without any external memory store.



\---



\## WhatsApp Deployment via Webhooks



To deploy this agent on WhatsApp, use the WhatsApp Business API via Meta

with a webhook-based architecture.



Flow:

&#x20; WhatsApp User

&#x20;      |

&#x20; WhatsApp Business API (Meta Cloud)

&#x20;      |

&#x20; FastAPI Webhook Server

&#x20;      |

&#x20;      - Parse incoming message

&#x20;      - Load session state from Redis (keyed by phone number)

&#x20;      - Run GRAPH.invoke(state)

&#x20;      - Save updated state back to Redis

&#x20;      - POST reply to WhatsApp Send Message API

&#x20;      |

&#x20; WhatsApp User sees the reply



Key Steps:

1\. Register a webhook in the Meta Developer Console

2\. Handle GET /webhook for the verification challenge

3\. Handle POST /webhook for incoming messages

4\. Store session state in Redis using phone number as key

5\. Send replies via the WhatsApp Cloud API



\---



\## Tech Stack



\- Python 3.11

\- LangGraph — agent orchestration and state management

\- LangChain Google GenAI — Gemini integration

\- Gemini 1.5 Flash — free-tier LLM via Google AI Studio

\- Local JSON — RAG knowledge base (no vector DB needed)



\---



\## Evaluation Checklist



\- Intent detection (greeting, product\_inquiry, high\_intent)

\- RAG from local knowledge base

\- Multi-turn memory across 5-6 turns

\- Lead collection one field at a time

\- Tool execution only after all fields collected

\- Clean modular code structure

\- WhatsApp deployment plan documented

\- requirements.txt included

