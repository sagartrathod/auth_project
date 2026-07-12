"""
FastAPI Application Entry Point

Application initialization:
- Middleware registration
- Router registration
- Exception handlers
- Startup events
- Shutdown events
"""


from contextlib import asynccontextmanager

from fastapi import FastAPI


from app.core.settings import settings

from app.core.logger import get_logger


from app.shared.middleware import (
    setup_cors,
    register_exception_handlers,
    RequestIDMiddleware,
    RequestLoggerMiddleware,
)


from app.auth.middleware import (
    AuthenticationMiddleware,
)


from app.auth.api.auth_routes import (
    router as auth_router,
)



logger = get_logger(
    __name__
)



# ======================================================
# Application Lifecycle
# ======================================================

@asynccontextmanager
async def lifespan(
    app: FastAPI,
):

    try:

        logger.info(
            "Application starting..."
        )


        # Future startup tasks
        #
        # await database.connect()
        # await redis.connect()


        yield



    finally:


        logger.info(
            "Application shutting down..."
        )


        # Future cleanup
        #
        # await database.close()
        # await redis.close()



# ======================================================
# Create Application
# ======================================================


def create_application() -> FastAPI:


    application = FastAPI(

        title=settings.APP_NAME,

        version=settings.APP_VERSION,

        debug=settings.DEBUG,

        lifespan=lifespan,

        docs_url="/docs",

        redoc_url="/redoc",

        openapi_url="/openapi.json",

    )



    # ==================================================
    # Middleware
    # ==================================================


    setup_cors(
        application
    )


    application.add_middleware(
        RequestIDMiddleware
    )


    application.add_middleware(
        RequestLoggerMiddleware
    )   


    application.add_middleware(
        AuthenticationMiddleware
    )



    # ==================================================
    # Exception Handlers
    # ==================================================


    register_exception_handlers(
        application
    )



    # ==================================================
    # API Routes
    # ==================================================


    application.include_router(

        auth_router,

        prefix=settings.API_PREFIX,

    )



    # ==================================================
    # Root Endpoint
    # ==================================================


    @application.get(
        "/",
        tags=[
            "Health"
        ]
    )
    async def root():


        return {

            "message":
                "Authentication Service Running",

            "service":
                settings.APP_NAME,

            "version":
                settings.APP_VERSION,

            "environment":
                settings.APP_ENV,

        }



    # ==================================================
    # Health Check
    # ==================================================


    @application.get(

        "/health",

        tags=[
            "Health"
        ]

    )
    async def health_check():


        return {

            "status": "ok",

            "service":
                settings.APP_NAME,

            "version":
                settings.APP_VERSION,

        }



    return application




# ======================================================
# Application Instance
# ======================================================


app = create_application()