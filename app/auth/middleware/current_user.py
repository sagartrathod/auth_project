"""
Current User Helper
"""


from fastapi import Request

from app.auth.exceptions import (
    UserNotFoundException,
)



class CurrentUserMiddleware:


    @staticmethod
    def get_user(
        request: Request,
    ):


        user = getattr(
            request.state,
            "user",
            None,
        )


        if not user:

            raise UserNotFoundException(
                "User authentication required."
            )


        return user