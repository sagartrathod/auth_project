"""
OTP SQL Queries
"""

# =====================================================
# Create OTP
# =====================================================

CREATE_OTP_QUERY = """
INSERT INTO otp_verifications
(
    user_id,
    otp_code,
    otp_type,
    expires_at
)
VALUES
(
    %(user_id)s,
    %(otp_code)s,
    %(otp_type)s,
    %(expires_at)s
)
RETURNING id;
"""

# =====================================================
# Latest Active OTP
# =====================================================

GET_ACTIVE_OTP_QUERY = """
SELECT
    id,
    user_id,
    otp_code,
    otp_type,
    expires_at,
    is_used
FROM otp_verifications
WHERE
    user_id = %(user_id)s
AND
    otp_type = %(otp_type)s
AND
    is_used = FALSE
ORDER BY created_at DESC
LIMIT 1;
"""

# =====================================================
# Verify OTP
# =====================================================

VERIFY_OTP_QUERY = """
SELECT
    id,
    user_id,
    otp_code,
    otp_type,
    expires_at,
    is_used
FROM otp_verifications
WHERE
    user_id = %(user_id)s
    AND otp_code = %(otp_code)s
    AND otp_type = %(otp_type)s
    AND is_used = FALSE
    AND expires_at > NOW()
LIMIT 1;
"""

# =====================================================
# Mark Used
# =====================================================

MARK_OTP_USED_QUERY = """
UPDATE otp_verifications
SET
    is_used = TRUE,
    updated_at = NOW()
WHERE id = %(otp_id)s;
"""

# =====================================================
# Delete Expired OTP
# =====================================================

DELETE_EXPIRED_OTP_QUERY = """
DELETE
FROM otp_verifications
WHERE
    expires_at < NOW();
"""