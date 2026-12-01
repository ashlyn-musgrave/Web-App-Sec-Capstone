# Testing Plan for Broken Authentication

### Vulnerabilities Identified in the App:

1 - Predictable and hardcoded signing secret

2 - Improper token signature validation

3 - Missing token expiration requirements

4 - Weak password requirements

5 - No login rate limiting

### Baseline Test Cases:

These tests should always pass (before and after app is hardened)

1 - test_empty_token: An empty JWT ("token") is rejected

2 - test_invalid_token: An invalid token is rejected

3 - test_token_preserves_username: Token preserves the username it was assigned

4 - test_token_preserves_userID: Token preserves the user_id is was assigned

5 - test_default_to_not_admin: New token should not have admin privileges by default

6 - test_admin_is_preserved: New admin token should have admin privileges

7 - test_token_has_issued_time: Token should contain the time it was issued

### Broken Authentication Test Cases:

These tests will all** fail until security improvements are implemented

1 - test_forged_admin_token: Attempts to log in as admin using a forged admin token

2 - test_forged_user_id: Attempts to log in to another user's account

3 - test_login_rate_limit: Attempts to log in to user account 10 times with incorrect credentials

4 - test_unsigned_token: Attempts to verify a token without a signature**

5 - test_weak_passwords: Attempts to create a new user account with a weak password

6 - test_invalid_signature: Attempts to verify a token with an invalid signature

7 - test_missing_exp_rejected: Verifies if a token is rejected without an expiration claim

8 - test_if_jwt_expires: Verifies if a token is generated with an expiration claim

** test_unsigned_token will PASS before app hardening. This occurs because the app accepts unsigned tokens if a signature is not present (a vulnerability). Whether or not the test "passes" depends on the error message received
