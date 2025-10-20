from contextlib import asynccontextmanager
from fastapi import FastAPI
from interview_pro.domain.config import get_settings
from interview_pro.domain.logging import setup_logging
from interview_pro.api.v1.routes import router as api_router
from interview_pro.domain.db import get_engine, Base
from interview_pro.domain.middleware.logging import RequestLoggerMiddleware
from interview_pro.domain.middleware.timing import TimingMiddleware
from interview_pro.domain.middleware.cors import get_cors_config
from interview_pro.domain.errors.errorhandler import DomainError, domain_error_handler, value_error_handler
from starlette.middleware.cors import CORSMiddleware

settings = get_settings()
setup_logging(settings.log_level)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: ensure tables exist for tests/dev without needing migrations
    engine = get_engine()
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Shutdown: cleanup if needed
    engine.dispose()


app = FastAPI(title=settings.app_name, lifespan=lifespan)

# Middleware (order matters: last added = first executed)
app.add_middleware(CORSMiddleware, **get_cors_config())
app.add_middleware(RequestLoggerMiddleware)
app.add_middleware(TimingMiddleware)

# exception handlers
app.exception_handler(DomainError)(domain_error_handler)
app.exception_handler(ValueError)(value_error_handler)

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/health")
def read_health():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)