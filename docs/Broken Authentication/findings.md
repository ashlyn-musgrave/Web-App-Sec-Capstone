# Authentication Testing Findings

Baseline Test Results

7/7 Tests Passed

Broken Authentication Test Cases (before vulnerability remediation)

1/8 Tests Passed

1 - test_forged_admin_token: FAIL 

    Expected Result: status code 401 (Unauthorized)
    Actual Result: status code 200 (OK)

2 - test_forged_user_id: FAIL

    Expected Result: status code 401 (Unauthorized)
    Actual Result: status code 200 (OK)

3 - test_login_rate_limit: FAIL

    Expected Result: status code 439 (Daily Quota Exceeded)
    Actual Result: status code 401 (Unauthorized)

4 - test_unsigned_token: PASS (see notes below)

    Expected Result: PASS (Token verification error: The specified alg is not allowed)
    Actual Result: PASS (Token verification error: When alg = "none", key value must be None)

5 - test_weak_passwords: Attempts to create a new user account with a weak password

    Expected Result: status code 400 (Bad Request)
    Actual Result: status code 200 (OK)

6 - test_invalid_signature: Attempts to verify a token with an invalid signature

    Expected Result: None (because token was rejected)
    Actual Result: data payload from token

7 - test_missing_exp_rejected: Verifies if a token is rejected without an expiration claim

    Expected Result: None (because token was rejected)
    Actual Result: data payload from token

8 - test_if_jwt_expires: Verifies if a token is generated with an expiration claim

    Expected Result: "exp" is found in JWT payload
    Actual Result: "exp" not found in JWT payload
