"""
Password Validation Rules
"""


import re



class PasswordValidator:


    MIN_LENGTH = 8


    @classmethod
    def validate(
        cls,
        password: str,
    ) -> bool:
        """
        Password strength validation.

        Rules:
        - Minimum 8 characters
        - One uppercase
        - One lowercase
        - One number
        - One special character
        """


        if len(password) < cls.MIN_LENGTH:

            return False


        if not re.search(
            r"[A-Z]",
            password,
        ):

            return False


        if not re.search(
            r"[a-z]",
            password,
        ):

            return False


        if not re.search(
            r"\d",
            password,
        ):

            return False


        if not re.search(
            r"[@$!%*?&]",
            password,
        ):

            return False


        return True



    @classmethod
    def validate_match(
        cls,
        password: str,
        confirm_password: str,
    ) -> bool:
        """
        Compare passwords.
        """

        return (
            password == confirm_password
        )