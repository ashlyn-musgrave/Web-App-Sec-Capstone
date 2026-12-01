import os
import unittest
import requests

from tests.helpers.test_accounts import create_test_account, delete_test_account

BASE_URL = os.getenv("BASE_URL", "http://localhost:5000")

class TestRateLimit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
         cls.user = create_test_account()

    @classmethod
    def tearDownClass(cls):
         delete_test_account(cls.user)

    def test_login_rate_limit(self):
            """Verify that excessive login attempts aren't allowed"""
            login_credentials = {
                "username": self.user["username"],
                "password": "not-the-password"
            }

            # attempts 5 logins
            for _ in range(11):
                response = requests.post(
                    f"{BASE_URL}/login",
                    json=login_credentials,
                    timeout=10
                )

                if response.status_code == 429:
                    break

                self.assertEqual(response.status_code, 401)

            self.assertEqual(response.status_code, 429, "Too many login attempts allowed")