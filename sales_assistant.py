"""Safe sales-reply drafting for Trend Hunter.

This module never invents prices, stock, delivery promises, order status or links.
It creates drafts only; sending is delegated to an explicitly authorized platform
connector after the account permissions and customer context are available.
"""
import json
import re
from pathlib import Path

EVENTS_PATH = Path("sales_events.json")
PRODUCTS_PATH = Path("verified_products.json")
OUTPUT_PATH = Path("sales_reply_queue.json")


def _text(value):
    return re.sub(r"\s+", " ", str(value or "")).strip()


def detect_intent(message):
    text = _text(message).casefold()
    groups = {
        "price": ("price", "kitne", "qeemat", "rate", "cost", "how much"),
        "availability": ("available", "stock", "maujood", "mil jay", "in stock"),
        "delivery": ("delivery", "deliver", "shipping", "kab tak", "kitne din"),
        "order": ("order", "buy", "purchase", "kharid", "mangwana", "link"),
        "compatibility": ("compatible", "compatibility", "support", "fit", "model", "kaam kare"),
        "complaint": ("damaged", "broken", "fault", "issue", "problem", "refund", "return", "wapis"),
    }
    for intent, words in groups.items():
        if any(word in text for word in words):
            return intent
    return "general"


def draft_reply(event, product=None):
    """Return a platform-ready draft without guessing missing product facts."""
    event = event if isinstance(event, dict) else {}
    product = product if isinstance(product, dict) else {}
    message = _text(event.get("message") or event.get("comment_text"))
    intent = detect_intent(message)
    name = _text(product.get("title") or event.get("product_title"))
    facts = []
    for key, label in (("price", "price"), ("stock", "stock status"),
                       ("delivery_estimate", "delivery estimate"),
                       ("verified_affiliate_url", "verified order link")):
        value = _text(product.get(key))
        if value:
            facts.append((label, value))
    fact_map = dict(facts)

    if not message:
        reply = "Boss, customer ka message text available nahi. Reply draft nahi banaya."
    elif intent == "price":
        reply = (f"{name} ki current price {fact_map['price']} hai." if name and "price" in fact_map
                 else "Ji, exact current price confirm karne ke liye product ka link ya naam share kar dein. Ghalat price batana nahi chahte.")
    elif intent == "availability":
        reply = (f"Ji, {name} ka stock status: {fact_map['stock']}." if name and "stock" in fact_map
                 else "Ji, stock live confirm karna zaroori hai. Aap product ka link share kar dein, hum exact availability check karte hain.")
    elif intent == "delivery":
        reply = (f"Delivery estimate: {fact_map['delivery estimate']}." if "delivery estimate" in fact_map
                 else "Delivery time aapke city aur seller par depend karta hai. Checkout par Daraz ka latest estimate confirm karein.")
    elif intent == "order":
        reply = (f"Order link: {fact_map['verified order link']}" if "verified order link" in fact_map
                 else "Order link abhi verify nahi hua. Verified Daraz link milte hi share karenge.")
    elif intent == "compatibility":
        reply = "Apne device ka exact brand aur model number bhej dein; compatibility confirm kiye baghair ghalat mashwara nahi denge."
    elif intent == "complaint":
        reply = "Afsos hua ke aapko masla hua. Order details aur issue ki tafseel inbox mein bhej dein; Daraz order/return policy ke mutabiq madad karenge."
    else:
        reply = "Shukriya! Aap product ka naam ya apna sawal thora detail mein bhej dein, hum madad karte hain."

    return {
        "event_id": _text(event.get("event_id") or event.get("comment_id") or event.get("message_id")),
        "platform": _text(event.get("platform")).lower(),
        "customer_message": message,
        "intent": intent,
        "reply": reply,
        "status": "draft_only",
        "send_allowed": False,
        "product": name,
    }


def build_queue(events, products=None):
    products = products if isinstance(products, dict) else {}
    output = []
    for event in events if isinstance(events, list) else []:
        event = event if isinstance(event, dict) else {}
        product_key = _text(event.get("product_key"))
        output.append(draft_reply(event, products.get(product_key, {})))
    return {"count": len(output), "notice": "Drafts only; no customer messages were sent.", "items": output}


def main():
    if not EVENTS_PATH.exists():
        EVENTS_PATH.write_text("[]\n", encoding="utf-8")
    if PRODUCTS_PATH.exists():
        products = json.loads(PRODUCTS_PATH.read_text(encoding="utf-8"))
    else:
        products = {}
    events = json.loads(EVENTS_PATH.read_text(encoding="utf-8"))
    queue = build_queue(events, products)
    OUTPUT_PATH.write_text(json.dumps(queue, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Prepared {queue['count']} safe reply drafts. No messages were sent.")


if __name__ == "__main__":
    main()
