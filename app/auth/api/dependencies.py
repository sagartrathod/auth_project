"""
Authentication Dependencies

Reusable FastAPI dependencies:
- JWT validation
- Current user extraction
- Active user validation
"""


from fastapi import Depends
from fastapi.security import (
    HTTPBearer,
    HTTPAuthorizationCredentials,
)


from app.shared.security import (
    JWTManager,
)


from app.shared.exceptions import (
    UnauthorizedException,
)


from app.auth.repositories import (
    AuthRepository,
)


security = HTTPBearer(
    auto_error=True
)



# ==========================================================
# Extract JWT Token
# ==========================================================

def get_token(
    credentials: HTTPAuthorizationCredentials = Depends(security),
) -> str:
    """
    Extract bearer token.
    """

    if not credentials:

        raise UnauthorizedException(
            "Authorization token required."
        )


    if credentials.scheme.lower() != "bearer":

        raise UnauthorizedException(
            "Invalid authentication scheme."
        )


    return credentials.credentials



# ==========================================================
# Validate Access Token
# ==========================================================

def get_current_user(
    token: str = Depends(get_token),
):
    """
    Decode access token and return user payload.
    """


    try:

        payload = JWTManager.decode_token(
            token
        )


        token_type = payload.get(
            "type"
        )


        if token_type != "access":

            raise UnauthorizedException(
                "Invalid access token."
            )


        user_id = payload.get(
            "user_id"
        )


        if not user_id:

            raise UnauthorizedException(
                "Invalid token payload."
            )


        user = AuthRepository.get_user_by_id(
            user_id
        )


        if not user:

            raise UnauthorizedException(
                "User not found."
            )


        return user



    except UnauthorizedException:

        raise


    except Exception:

        raise UnauthorizedException(
            "Invalid or expired token."
        )



# ==========================================================
# Current Active User
# ==========================================================

def get_current_active_user(
    current_user=Depends(get_current_user),
):

    if not current_user.get(
        "is_active",
        False,
    ):

        raise UnauthorizedException(
            "User account is inactive."
        )


    return current_user



# ==========================================================
# Verified User Only
# ==========================================================

def get_verified_user(
    current_user=Depends(get_current_active_user),
):

    if not current_user.get(
        "is_verified",
        False,
    ):

        raise UnauthorizedException(
            "Email verification required."
        )


    return current_user