"""
User Authentication SQL Queries
"""

# =====================================================
# Create User
# =====================================================

CREATE_USER_QUERY = """
INSERT INTO users
(
    first_name,
    last_name,
    email,
    password_hash,
    is_verified,
    is_active
)
VALUES
(
    %(first_name)s,
    %(last_name)s,
    %(email)s,
    %(password_hash)s,
    FALSE,
    TRUE
)
RETURNING
    id,
    first_name,
    last_name,
    email,
    is_verified,
    is_active,
    created_at,
    updated_at;
"""


# =====================================================
# Find User By Email
# =====================================================

GET_USER_BY_EMAIL_QUERY = """
SELECT
    id,
    first_name,
    last_name,
    email,
    password_hash,
    is_verified,
    is_active,
    created_at,
    updated_at
FROM users
WHERE email = %(email)s
LIMIT 1;
"""


# =====================================================
# Find User By ID
# =====================================================

GET_USER_BY_ID_QUERY = """
SELECT
    id,
    first_name,
    last_name,
    email,
    password_hash,
    is_verified,
    is_active,
    created_at,
    updated_at
FROM users
WHERE id = %(user_id)s
LIMIT 1;
"""


# =====================================================
# Update Password
# =====================================================

UPDATE_PASSWORD_QUERY = """
UPDATE users
SET
    password_hash = %(password_hash)s,
    updated_at = NOW()
WHERE id = %(user_id)s
RETURNING
    id,
    email,
    updated_at;
"""


# =====================================================
# Verify Email
# =====================================================

VERIFY_EMAIL_QUERY = """
UPDATE users
SET
    is_verified = TRUE,
    updated_at = NOW()
WHERE email = %(email)s
RETURNING
    id,
    email,
    is_verified,
    updated_at;
"""


# =====================================================
# Deactivate User
# =====================================================

DEACTIVATE_USER_QUERY = """
UPDATE users
SET
    is_active = FALSE,
    updated_at = NOW()
WHERE id = %(user_id)s
RETURNING
    id,
    email,
    is_active,
    updated_at;
"""