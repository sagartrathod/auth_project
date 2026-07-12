"""
Authorization Middleware

Role and permission checking.
"""


from functools import wraps

from app.auth.exceptions import (
    InvalidTokenException,
)



class AuthorizationMiddleware:


    @staticmethod
    def require_role(
        allowed_roles: list[str],
    ):


        def decorator(func):


            @wraps(func)
            async def wrapper(
                *args,
                **kwargs,
            ):


                user = kwargs.get(
                    "current_user"
                )


                if not user:

                    raise InvalidTokenException(
                        "User not authenticated."
                    )


                role = user.get(
                    "role"
                )


                if role not in allowed_roles:

                    raise InvalidTokenException(
                        "Insufficient permissions."
                    )


                return await func(
                    *args,
                    **kwargs
                )


            return wrapper


        return decorator