"""
Authentication Controller

Handles HTTP request processing
and communicates with services.
"""


from app.auth.services import (
    AuthService,
    RefreshTokenService,
    SessionService,
    OTPService,
    EmailService,
)



from app.auth.schemas import (
    RegisterRequest,
    LoginRequest,
    RefreshTokenRequest,
    ChangePasswordRequest,
    ForgotPasswordRequest,
    ResetPasswordRequest,
    VerifyEmailRequest,
    ResendOTPRequest,
)



class AuthController:


    def __init__(self):

        self.auth_service = (
            AuthService()
        )

        self.session_service = (
            SessionService()
        )

        self.refresh_token_service = (
            RefreshTokenService()
        )

        self.otp_service = (
            OTPService()
        )

        self.email_service = (
            EmailService()
        )



    # =================================================
    # Register
    # =================================================

    def register(
        self,
        request: RegisterRequest,
    ):


        user = (
            self.auth_service
            .register(
                request
            )
        )


        return {

            "message":
            "User registered successfully.",

            "user":
            user,

        }



    # =================================================
    # Login
    # =================================================

    def login(
        self,
        request: LoginRequest,
    ):


        result = (
            self.auth_service
            .login(
                request
            )
        )


        return {

            "message":
            "Login successful.",

            "data":
            result,

        }



    # =================================================
    # Logout
    # =================================================

    def logout(
        self,
        current_user,
    ):


        self.session_service.revoke_session(
            current_user["id"]
        )


        return {

            "message":
            "Logout successful."

        }



    # =================================================
    # Refresh Token
    # =================================================

    def refresh_token(
        self,
        request: RefreshTokenRequest,
    ):


        payload = (
            self.refresh_token_service
            .validate(
                request.refresh_token
            )
        )


        access_token = (
            self.refresh_token_service
            .generate(
                payload["user_id"]
            )
        )


        return {

            "access_token":
            access_token,

            "token_type":
            "bearer",

        }



    # =================================================
    # Current User
    # =================================================

    def get_me(
        self,
        current_user,
    ):


        return {

            "user":
            current_user

        }



    # =================================================
    # Change Password
    # =================================================

    def change_password(
        self,
        current_user,
        request: ChangePasswordRequest,
    ):

        return self.auth_service.change_password(
            user_id=current_user["id"],
            current_password=request.current_password,
            new_password=request.new_password,
        )



    # =================================================
    # Forgot Password
    # =================================================

    def forgot_password(
        self,
        request: ForgotPasswordRequest,
    ):

        return self.auth_service.forgot_password(
            email=request.email,
        )



    # =================================================
    # Reset Password
    # =================================================

    def reset_password(
        self,
        request: ResetPasswordRequest,
    ):

        return self.auth_service.reset_password(
            email=request.email,
            otp=request.otp,
            new_password=request.new_password,
        )



    # =================================================
    # Send Verification OTP
    # =================================================

    def send_verification_otp(
        self,
        current_user,
    ):


        otp = (
            self.otp_service
            .generate()
        )


        self.email_service.send_email(

            current_user["email"],

            "Email Verification OTP",

            f"Your OTP is {otp}"

        )


        return {

            "message":
            "Verification OTP sent."

        }



    # =================================================
    # Verify Email
    # =================================================

    def verify_email(
        self,
        request: VerifyEmailRequest,
    ):


        result = (
            self.auth_service
            .verify_email(
                request
            )
        )


        return {

            "message":
            "Email verified successfully."

        }



    # =================================================
    # Resend OTP
    # =================================================

    def resend_otp(
        self,
        request: ResendOTPRequest,
    ):


        otp = (
            self.otp_service
            .generate()
        )


        self.email_service.send_email(

            request.email,

            "OTP",

            f"Your OTP is {otp}"

        )


        return {

            "message":
            "OTP resent successfully."

        }