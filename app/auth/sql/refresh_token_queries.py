"""
Refresh Token SQL Queries
"""


# =====================================================
# Store Refresh Token
# =====================================================

CREATE_REFRESH_TOKEN_QUERY = """
INSERT INTO refresh_tokens
(
    user_id,
    token,
    expires_at
)
VALUES
(
    %(user_id)s,
    %(token)s,
    %(expires_at)s
)
RETURNING id;
"""


# =====================================================
# Find Refresh Token
# =====================================================

GET_REFRESH_TOKEN_QUERY = """
SELECT
    id,
    user_id,
    token,
    expires_at,
    revoked
FROM refresh_tokens
WHERE token = %(token)s;
"""


# =====================================================
# Revoke Refresh Token
# =====================================================

REVOKE_REFRESH_TOKEN_QUERY = """
UPDATE refresh_tokens
SET
    revoked = TRUE,
    updated_at = NOW()
WHERE token = %(token)s;
"""


# =====================================================
# Delete User Tokens
# =====================================================

DELETE_USER_REFRESH_TOKENS_QUERY = """
DELETE FROM refresh_tokens
WHERE user_id = %(user_id)s;
"""