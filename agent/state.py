"""
agent/state.py
LangGraph state definition for the AutoStream agent.
"""

from typing import Annotated, Literal, Optional
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict


class LeadInfo(TypedDict, total=False):
    name: Optional[str]
    email: Optional[str]
    platform: Optional[str]


class AgentState(TypedDict):
    # Full conversation history (managed by LangGraph's add_messages reducer)
    messages: Annotated[list, add_messages]

    # Detected intent for the latest user turn
    intent: Literal["greeting", "product_inquiry", "high_intent", "unknown"]

    # Lead collection progress
    lead_info: LeadInfo

    # Whether the lead has been successfully captured
    lead_captured: bool

    # Whether we are currently in lead-collection mode
    collecting_lead: bool
