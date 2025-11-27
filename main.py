from fastapi import FastAPI
from fastapi.middleware.trustedhost import TrustedHostMiddleware

from source.auth.routes import router as auth_router
from source.core.config import settings
from source.customers.routes import router as customers_router
from source.freelancers.routes import router as freelancers_router
from source.users.routes import router as users_router

app = FastAPI(
    version=settings.VERSION,
    description=settings.DESCRIPTION,
    title=settings.API_APP_NAME,
    debug=settings.DEBUG,
    swagger_ui_parameters={
        "displayRequestDuration": True,
    },
)

app.include_router(router=auth_router)
app.include_router(router=users_router)
app.include_router(router=freelancers_router)
app.include_router(router=customers_router)

app.add_middleware(TrustedHostMiddleware, allowed_hosts=settings.allowed_hosts)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
