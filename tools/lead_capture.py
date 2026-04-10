"""
tools/lead_capture.py
Mock lead capture tool for AutoStream agent.
"""

import json
from datetime import datetime


def mock_lead_capture(name: str, email: str, platform: str) -> dict:
    """
    Simulates capturing a qualified lead into a CRM or backend system.
    In production, this would POST to a real API endpoint.

    Args:
        name:     Full name of the prospect
        email:    Email address of the prospect
        platform: Creator platform (YouTube, Instagram, TikTok, etc.)

    Returns:
        A dict confirming the captured lead.
    """
    lead = {
        "status": "success",
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "lead": {
            "name": name,
            "email": email,
            "platform": platform,
            "product_interest": "AutoStream Pro Plan",
        },
    }

    # Pretty-print to console (simulates backend logging)
    print("\n" + "=" * 50)
    print("✅  LEAD CAPTURED SUCCESSFULLY")
    print("=" * 50)
    print(f"  Name     : {name}")
    print(f"  Email    : {email}")
    print(f"  Platform : {platform}")
    print(f"  Time     : {lead['timestamp']}")
    print("=" * 50 + "\n")

    return lead
