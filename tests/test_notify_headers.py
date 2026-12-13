"""Digest emails must carry List-Unsubscribe headers (Gmail bulk sender rules)."""

import unittest
from unittest.mock import patch

import notify


class TestListUnsubscribeHeaders(unittest.TestCase):
    def test_personal_email_has_list_unsubscribe_headers(self):
        with patch.object(notify, "SENDER_EMAIL", "bot@gmail.com"):
            msg = notify._build_personal_email("<p>hi</p>", "Digest", "user@example.com")

        self.assertIsNotNone(
            msg.get("List-Unsubscribe"), "List-Unsubscribe header missing from digest email"
        )
        self.assertEqual(
            msg["List-Unsubscribe"],
            "<mailto:bot@gmail.com?subject=Unsubscribe>",
        )
        self.assertIsNone(
            msg.get("List-Unsubscribe-Post"),
            "List-Unsubscribe-Post must not be sent with a mailto: target (RFC 8058 needs https)",
        )


if __name__ == "__main__":
    unittest.main()
