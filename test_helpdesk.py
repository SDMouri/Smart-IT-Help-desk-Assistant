import json
import unittest

import helpdesk_python as hp
import helpdesk_ai_assistant as ai


class TestAnalytics(unittest.TestCase):
    def test_total(self):
        self.assertEqual(len(hp.tickets), 16)

    def test_status_counts(self):
        self.assertEqual(hp.count_by_status(hp.tickets, "Open"), 4)
        self.assertEqual(hp.count_by_status(hp.tickets, "Closed"), 12)

    def test_invalid_status(self):
        self.assertIsNone(hp.count_by_status(hp.tickets, "Pending"))

    def test_sla_breaches(self):
        self.assertEqual(hp.get_sla_breaches(hp.tickets), [102, 104, 109, 111])

    def test_average_resolution(self):
        self.assertEqual(round(hp.average_resolution(hp.tickets), 2), 13.5)

    def test_department_summary(self):
        self.assertEqual(hp.department_summary(hp.tickets),
                         {"HR": 4, "Finance": 4, "IT": 4, "Sales": 4})

    def test_priority_counts(self):
        self.assertEqual(hp.count_by(hp.tickets, "priority", ["Low", "Medium", "High", "Critical"]),
                         {"Low": 3, "Medium": 5, "High": 5, "Critical": 3})


class TestAssistant(unittest.TestCase):
    def test_classify_network_over_hardware(self):
        self.assertEqual(ai.classify_issue("My laptop is connected to Wi-Fi but internet is not working"), "Network")

    def test_faq_match(self):
        self.assertIn("password reset portal", ai.answer_question("I forgot my password"))

    def test_no_match(self):
        self.assertEqual(ai.answer_question("Tell me a joke"), ai.NOT_FOUND_MESSAGE)

    def test_agent_json(self):
        result = json.loads(ai.helpdesk_agent("Tell me a joke"))
        self.assertEqual(result["status"], "escalated")
        self.assertEqual(set(result), {"category", "action", "status"})

    def test_json_request(self):
        out = json.loads(ai.handle_json_request(
            '{"employee_id": 101, "department": "HR", "question": "wifi not working"}'))
        self.assertEqual(out["detected_category"], "Network")


if __name__ == "__main__":
    unittest.main()
