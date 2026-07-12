"""
User Session SQL Queries
"""


# =====================================================
# Create Session
# =====================================================

CREATE_SESSION_QUERY = """
INSERT INTO user_sessions
(
    user_id,
    access_token,
    refresh_token,
    ip_address,
    user_agent,
    expires_at
)
VALUES
(
    %(user_id)s,
    %(access_token)s,
    %(refresh_token)s,
    %(ip_address)s,
    %(user_agent)s,
    %(expires_at)s
)
RETURNING id;
"""


# =====================================================
# Get Session
# =====================================================

GET_SESSION_QUERY = """
SELECT
    id,
    user_id,
    refresh_token,
    is_active,
    expires_at
FROM user_sessions
WHERE refresh_token = %(refresh_token)s;
"""


# =====================================================
# Logout Session
# =====================================================

LOGOUT_SESSION_QUERY = """
UPDATE user_sessions
SET
    is_active = FALSE,
    logout_at = NOW()
WHERE refresh_token = %(refresh_token)s;
"""


# =====================================================
# Delete Expired Sessions
# =====================================================

DELETE_EXPIRED_SESSIONS_QUERY = """
DELETE FROM user_sessions
WHERE expires_at < NOW();
"""