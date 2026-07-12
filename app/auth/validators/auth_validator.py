"""
Authentication Business Validators
"""


from app.auth.validators.email_validator import (
    EmailValidator,
)

from app.auth.validators.password_validator import (
    PasswordValidator,
)



class AuthValidator:


    @staticmethod
    def validate_register(
        email: str,
        password: str,
    ):
        """
        Validate registration data.
        """


        if not EmailValidator.validate(
            email
        ):

            raise ValueError(
                "Invalid email format."
            )


        if not PasswordValidator.validate(
            password
        ):

            raise ValueError(
                "Weak password."
            )



    @staticmethod
    def validate_login(
        email: str,
        password: str,
    ):

        if not email:

            raise ValueError(
                "Email required."
            )


        if not password:

            raise ValueError(
                "Password required."
            )