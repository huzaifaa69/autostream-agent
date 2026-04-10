from dotenv import load_dotenv
load_dotenv()

import os
import re
from typing import Literal

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langgraph.graph import END, StateGraph

from agent.rag import KB_CONTEXT
from agent.state import AgentState
from tools.lead_capture import mock_lead_capture

LLM = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0.3,
    google_api_key=os.environ["GOOGLE_API_KEY"],
)

SYSTEM_PROMPT = f"""You are the AutoStream AI assistant for a video editing SaaS.
Answer questions using ONLY the knowledge base. Be concise and warm.
When collecting lead info ask for Name, Email, Platform ONE AT A TIME.

{KB_CONTEXT}
"""

INTENT_PROMPT = """Classify intent into ONE of: greeting, product_inquiry, high_intent
Reply with ONLY the label."""

def intent_classifier(state):
    last = next((m for m in reversed(state["messages"]) if isinstance(m, HumanMessage)), None)
    if not last:
        return {**state, "intent": "unknown"}
    res = LLM.invoke([SystemMessage(content=INTENT_PROMPT), HumanMessage(content=last.content)])
    raw = res.content.strip().lower()
    intent = "high_intent" if "high_intent" in raw else "product_inquiry" if "product_inquiry" in raw else "greeting" if "greeting" in raw else "unknown"
    return {**state, "intent": intent}

def responder(state):
    msgs = [SystemMessage(content=SYSTEM_PROMPT)] + state["messages"]
    reply = LLM.invoke(msgs)
    return {**state, "messages": [reply]}

def lead_collector(state):
    lead = dict(state.get("lead_info") or {})
    last = next((m for m in reversed(state["messages"]) if isinstance(m, HumanMessage)), None)
    if last:
        text = last.content
        if not lead.get("email"):
            m = re.search(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", text)
            if m: lead["email"] = m.group()
        for p in ["youtube","instagram","tiktok","twitter","facebook","linkedin"]:
            if not lead.get("platform") and p in text.lower():
                lead["platform"] = p.capitalize()
        if not lead.get("name"):
            m = re.search(r"(?:i(?:'m| am)|my name is|call me)\s+([A-Z][a-z]+(?:\s[A-Z][a-z]+)?)", text, re.IGNORECASE)
            if not m: m = re.search(r"^([A-Z][a-z]+(?:\s[A-Z][a-z]+)?)$", text)
            if m: lead["name"] = m.group(1).strip()
    if not lead.get("name"):
        q = "Could you share your full name?"
    elif not lead.get("email"):
        q = f"Thanks {lead['name']}! What is your email address?"
    elif not lead.get("platform"):
        q = "Which creator platform do you use? (YouTube, Instagram, TikTok...)"
    else:
        return {**state, "lead_info": lead, "collecting_lead": True, "messages": []}
    return {**state, "lead_info": lead, "collecting_lead": True, "messages": [AIMessage(content=q)]}

def lead_executor(state):
    lead = state["lead_info"]
    mock_lead_capture(name=lead["name"], email=lead["email"], platform=lead["platform"])
    msg = f"You are all set, {lead['name']}! We will reach out to {lead['email']} shortly. Welcome to AutoStream!"
    return {**state, "lead_captured": True, "collecting_lead": False, "messages": [AIMessage(content=msg)]}

def route_after_classifier(state):
    if state.get("collecting_lead") and not state.get("lead_captured"): return "lead_collector"
    if state.get("intent") == "high_intent": return "lead_collector"
    return "responder"

def route_after_collector(state):
    lead = state.get("lead_info") or {}
    if lead.get("name") and lead.get("email") and lead.get("platform"): return "lead_executor"
    return "__end__"

def build_graph():
    b = StateGraph(AgentState)
    b.add_node("intent_classifier", intent_classifier)
    b.add_node("responder", responder)
    b.add_node("lead_collector", lead_collector)
    b.add_node("lead_executor", lead_executor)
    b.set_entry_point("intent_classifier")
    b.add_conditional_edges("intent_classifier", route_after_classifier, {"lead_collector":"lead_collector","lead_executor":"lead_executor","responder":"responder"})
    b.add_conditional_edges("lead_collector", route_after_collector, {"lead_executor":"lead_executor","__end__":END})
    b.add_edge("responder", END)
    b.add_edge("lead_executor", END)
    return b.compile()

GRAPH = build_graph()