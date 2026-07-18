import json
import os
import urllib.request


SYSTEM_PROMPT = (
    "You are SilverSkill Assistant, a concise helpful AI agent for a marketplace "
    "that connects retired professionals with clients. Answer only about signup, "
    "service requests, trust, pricing, admin approval, contact, and launch."
)


def detect_intent(message):
    text = message.lower()
    groups = {
        "signup": ["sign up", "signup", "register", "join", "retiree"],
        "request": ["request", "hire", "book", "contact", "service"],
        "pricing": ["price", "cost", "commission", "payment", "pay"],
        "trust": ["verify", "verified", "trust", "safe", "approval"],
        "contact": ["email", "support", "founder"],
        "launch": ["launch", "mvp", "first", "start", "bangalore"],
    }
    for intent, words in groups.items():
        if any(word in text for word in words):
            return intent
    return "general"


def local_answer(intent):
    answers = {
        "signup": "Retired professionals can sign up, choose the retiree option, create a profile, and add services. New profiles stay pending until an admin approves them.",
        "request": "Clients can browse services, open a listing, and click Request service. The backend stores the request and the retiree can follow up directly.",
        "pricing": "For this MVP, SilverSkill uses request-based hiring instead of payments. Payments and commission can be added after the request flow proves demand.",
        "trust": "Profiles and service listings need admin approval before they appear publicly. This keeps the first marketplace curated and safer.",
        "contact": "You can contact the SilverSkill team at hkprajwal78@gmail.com.",
        "launch": "Best first step: onboard 10 retirees manually, approve profiles, add 10-20 services, test requests, then promote through Bangalore WhatsApp and LinkedIn groups.",
        "general": "SilverSkill helps retired professionals turn experience into flexible service opportunities while clients access trusted expertise. Ask me about signup, requests, pricing, trust, or launch.",
    }
    return answers[intent]


def openai_answer(message, history):
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        return None

    payload = {
        "model": os.environ.get("OPENAI_MODEL", "gpt-4.1-mini"),
        "input": [
            {"role": "system", "content": SYSTEM_PROMPT},
            *[{"role": item["role"], "content": item["message"]} for item in history[-8:]],
            {"role": "user", "content": message},
        ],
    }
    request = urllib.request.Request(
        "https://api.openai.com/v1/responses",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=12) as response:
            data = json.loads(response.read().decode("utf-8"))
        return data.get("output_text")
    except Exception:
        return None


def answer(message, history):
    intent = detect_intent(message)
    return intent, openai_answer(message, history) or local_answer(intent)
