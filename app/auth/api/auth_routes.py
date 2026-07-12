"""
Authentication API Routes

All authentication related endpoints.
"""


from fastapi import APIRouter, Depends, status


from app.auth.api.dependencies import (
    get_current_user,
)


from app.auth.controllers.auth_controller import (
    AuthController,
)


from app.auth.schemas.auth_schema import (
    RegisterRequest,
    LoginRequest,
    ForgotPasswordRequest,
    ResetPasswordRequest,
    ChangePasswordRequest,
    VerifyEmailRequest,
    ResendOTPRequest
)

from app.auth.schemas.token_schema import (
    RefreshTokenRequest,
)



router = APIRouter(
    prefix="/auth",
    tags=[
        "Authentication"
    ],
)


controller = AuthController()



# ==========================================================
# REGISTER
# ==========================================================

@router.post(
    "/register",
    status_code=status.HTTP_201_CREATED,
)
def register(
    request: RegisterRequest,
):

    return controller.register(
        request
    )



# ==========================================================
# LOGIN
# ==========================================================

@router.post(
    "/login"
)
def login(
    request: LoginRequest,
):

    return controller.login(
        request
    )



# ==========================================================
# LOGOUT
# ==========================================================

@router.post(
    "/logout"
)
def logout(
    current_user=Depends(
        get_current_user
    ),
):

    return controller.logout(
        current_user
    )



# ==========================================================
# REFRESH TOKEN
# ==========================================================

@router.post(
    "/refresh-token"
)
def refresh_token(
    request: RefreshTokenRequest,
):

    return controller.refresh_token(
        request
    )



# ==========================================================
# CURRENT USER PROFILE
# ==========================================================

@router.get(
    "/me"
)
def get_profile(
    current_user=Depends(
        get_current_user
    ),
):

    return controller.get_me(
        current_user
    )



# ==========================================================
# CHANGE PASSWORD
# ==========================================================

@router.put(
    "/change-password"
)
def change_password(
    request: ChangePasswordRequest,
    current_user=Depends(
        get_current_user
    ),
):

    return controller.change_password(
        current_user,
        request,
    )



# ==========================================================
# FORGOT PASSWORD
# ==========================================================

@router.post(
    "/forgot-password"
)
def forgot_password(
    request: ForgotPasswordRequest,
):
    return controller.forgot_password(
        request
    )



# ==========================================================
# RESET PASSWORD
# ==========================================================

@router.post(
    "/reset-password"
)
def reset_password(
    request: ResetPasswordRequest,
):

    return controller.reset_password(
        request
    )



# ==========================================================
# SEND VERIFICATION OTP
# ==========================================================

@router.post(
    "/send-verification-otp"
)
def send_verification_otp(
    current_user=Depends(
        get_current_user
    ),
):

    return controller.send_verification_otp(
        current_user
    )



# ==========================================================
# VERIFY EMAIL
# ==========================================================

@router.post(
    "/verify-email"
)
def verify_email(
    request: VerifyEmailRequest,
):

    return controller.verify_email(
        request
    )



# ==========================================================
# RESEND OTP
# ==========================================================

@router.post(
    "/resend-otp"
)
def resend_otp(
    request: ResendOTPRequest,
):

    return controller.resend_otp(
        request
    )