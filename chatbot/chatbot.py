from chatbot.agent import route_intent
from tools.order_tools import get_order_status
from tools.return_tools import create_return_request
from tools.refund_tools import get_refund_policy
from rag.chain import ask
from chatbot.logger import log_interaction
from chatbot.evaluator import evaluate_response
import re


def chatbot_response(user_message):

    # ---------- RAG for FAQ/Policy Questions ----------
    if any(word in user_message.lower() for word in [
        "policy", "shipping", "delivery", "faq", "payment"
    ]):
        response = ask(user_message)
        log_interaction(user_message, "rag", response)
        evaluate_response(response)
        return response

    # ---------- Intent Routing ----------
    intent = route_intent(user_message)
    print("INTENT:", intent)

    # ---------- ORDER TOOL ----------
    if intent == "order_tool":
        match = re.search(r"(ORD\d+)", user_message, re.IGNORECASE)

        if match:
            response = get_order_status(match.group().upper())
        else:
            response = "Please provide your Order ID (e.g. ORD1001)."

    # ---------- RETURN TOOL ----------
    elif intent == "return_tool":
        match = re.search(r"(ORD\d+)", user_message, re.IGNORECASE)

        if match:
            response = create_return_request(match.group().upper(), "User request")
        else:
            response = "Please provide your Order ID."

    # ---------- REFUND TOOL ----------
    elif intent == "refund_tool":
        response = get_refund_policy()

    # ---------- RAG ----------
    elif intent == "rag":
        response = ask(user_message)

    # ---------- FALLBACK ----------
    else:
        response = "I'm not sure. Let me connect you to a human support agent."

    log_interaction(user_message, intent, response)
    evaluate_response(response)

    return response