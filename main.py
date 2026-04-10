from dotenv import load_dotenv
load_dotenv()

import os
import sys

from langchain_core.messages import AIMessage, HumanMessage

from agent.graph import GRAPH
from agent.state import AgentState


def check_api_key():
    pass


BANNER = """
╔══════════════════════════════════════════════════════╗
║   AutoStream AI Assistant  •  Powered by Inflx       ║
║   Type your message below. Press Ctrl+C to quit.     ║
╚══════════════════════════════════════════════════════╝
"""


def run():
    check_api_key()
    print(BANNER)

    state: AgentState = {
        "messages": [],
        "intent": "unknown",
        "lead_info": {},
        "lead_captured": False,
        "collecting_lead": False,
    }

    opening = (
        "Hey there! 👋 Welcome to AutoStream — your AI-powered video editing partner. "
        "How can I help you today? Feel free to ask about our plans, features, or anything else!"
    )
    print(f"\n🤖  AutoStream: {opening}\n")
    state["messages"].append(AIMessage(content=opening))

    while True:
        try:
            user_input = input("👤  You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\nGoodbye! 👋")
            break

        if not user_input:
            continue

        if user_input.lower() in {"exit", "quit", "bye"}:
            print("\n🤖  AutoStream: Thanks for chatting! Have a great day. 🎬\n")
            break

        state["messages"].append(HumanMessage(content=user_input))

        try:
            result = GRAPH.invoke(state)
        except Exception as e:
            print(f"\n⚠️  Agent error: {e}\n")
            continue

        state = result

        ai_messages = [m for m in state["messages"] if isinstance(m, AIMessage)]
        if ai_messages:
            latest = ai_messages[-1]
            text = latest.content.replace("**", "")
            print(f"\n🤖  AutoStream: {text}\n")

        if state.get("lead_captured"):
            print("✅  Lead captured! The agent has completed the qualification flow.\n")
            break


if __name__ == "__main__":
    run()