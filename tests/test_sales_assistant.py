import unittest

from sales_assistant import build_queue, detect_intent, draft_reply


class SalesAssistantTests(unittest.TestCase):
    def test_detects_common_customer_intents(self):
        self.assertEqual(detect_intent("Is ki price kitni hai?"), "price")
        self.assertEqual(detect_intent("Stock available hai?"), "availability")
        self.assertEqual(detect_intent("Delivery kab tak hogi?"), "delivery")
        self.assertEqual(detect_intent("Order link send karo"), "order")
        self.assertEqual(detect_intent("Will this fit my phone model?"), "compatibility")
        self.assertEqual(detect_intent("Product damaged aya"), "complaint")

    def test_never_invents_price_or_affiliate_link(self):
        price = draft_reply({"message": "Price?"})
        order = draft_reply({"message": "Order link send karo"})
        self.assertIn("exact current price", price["reply"])
        self.assertIn("Ghalat price", price["reply"])
        self.assertIn("verify nahi hua", order["reply"])
        self.assertFalse(price["send_allowed"])
        self.assertFalse(order["send_allowed"])
        self.assertEqual(price["status"], "draft_only")

    def test_uses_only_supplied_verified_facts(self):
        result = draft_reply(
            {"message": "price?", "product_title": "USB cable"},
            {"title": "USB cable", "price": "Rs. 500"}
        )
        self.assertEqual(result["reply"], "USB cable ki current price Rs. 500 hai.")

    def test_delivery_and_complaint_responses_are_safe(self):
        delivery = draft_reply({"message": "Delivery kab tak hogi?"})
        complaint = draft_reply({"message": "I need a refund, item broken"})
        self.assertIn("Daraz", delivery["reply"])
        self.assertIn("Daraz order/return policy", complaint["reply"])

    def test_queue_is_draft_only(self):
        queue = build_queue([
            {"event_id": "1", "platform": "facebook", "message": "Stock available?"}
        ])
        self.assertEqual(queue["count"], 1)
        self.assertIn("no customer messages were sent", queue["notice"])
        self.assertFalse(queue["items"][0]["send_allowed"])


if __name__ == "__main__":
    unittest.main()
