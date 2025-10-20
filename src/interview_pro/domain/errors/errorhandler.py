from fastapi import Request
from fastapi.responses import JSONResponse
from starlette import status

# Domain error you can raise from services/repos
class DomainError(Exception):
    def __init__(self, message: str, code: int = status.HTTP_400_BAD_REQUEST):
        self.message = message
        self.code = code
        super().__init__(message)

async def domain_error_handler(request: Request, exc: DomainError):
    return JSONResponse(
        status_code=exc.code,
        content={"error": exc.message, "path": request.url.path},
    )

async def value_error_handler(request: Request, exc: ValueError):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"error": str(exc), "path": request.url.path},
    )
