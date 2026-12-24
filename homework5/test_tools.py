"""Offline checks. No model or credentials required."""
import unittest
from agents import check_order_status, check_return_eligibility, get_store_hours, check_skill_demand


class ToolTests(unittest.TestCase):
    def test_orders(self):
        for number, status in [("001", "Shipped"), ("002", "Processing"), ("003", "Delivered"),
                               ("042", "Cancelled"), ("999", "Order not found")]:
            self.assertTrue(check_order_status.invoke({"order_id": "ORD-" + number}).startswith(status))

    def test_boundary(self):
        for days, expected in [(0, "is eligible"), (30, "is eligible"), (31, "not eligible"),
                               (-1, "check the purchase date")]:
            self.assertIn(expected, check_return_eligibility.invoke(
                {"product_name": "Mouse", "days_since_purchase": days}))

    def test_hours(self):
        self.assertEqual(get_store_hours.invoke({}),
                         "Monday–Friday: 9:00–18:00, Saturday: 10:00–16:00, Sunday: Closed")

    def test_skills(self):
        for skill in ["Python", "React", "AWS", "Kubernetes", "LangChain", "SQL"]:
            self.assertIn("HIGH", check_skill_demand.invoke({"skill": skill}))
        self.assertIn("normal", check_skill_demand.invoke({"skill": "CSS"}))


if __name__ == "__main__":
    unittest.main()
