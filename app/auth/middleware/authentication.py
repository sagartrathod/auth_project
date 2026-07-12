from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

from app.shared.security import JWTManager
from app.auth.exceptions import InvalidTokenException


class AuthenticationMiddleware(BaseHTTPMiddleware):

    PUBLIC_PREFIXES = (
        "/docs",
        "/redoc",
    )

    PUBLIC_PATHS = {
        "/",
        "/health",
        "/openapi.json",
        "/api/v1/auth/register",
        "/api/v1/auth/login",
        "/api/v1/auth/refresh-token",
        "/api/v1/auth/verify-email",
        "/api/v1/auth/resend-otp",
        "/api/v1/auth/forgot-password",
        "/api/v1/auth/reset-password",
    }

    async def dispatch(
        self,
        request: Request,
        call_next,
    ):

        path = request.url.path

        if (
            path in self.PUBLIC_PATHS
            or path.startswith(self.PUBLIC_PREFIXES)
        ):
            return await call_next(request)

        authorization = request.headers.get("Authorization")

        if not authorization:
            raise InvalidTokenException(
                "Authorization token missing."
            )

        try:

            scheme, token = authorization.split()

            if scheme.lower() != "bearer":
                raise InvalidTokenException(
                    "Invalid token scheme."
                )

            payload = JWTManager.decode_token(token)

            if payload.get("type") != "access":
                raise InvalidTokenException(
                    "Invalid access token."
                )

            request.state.user = payload

        except ValueError:
            raise InvalidTokenException(
                "Invalid authorization header."
            )

        except InvalidTokenException:
            raise

        except Exception as exc:
            raise InvalidTokenException(
                "Invalid or expired token."
            ) from exc

        return await call_next(request)