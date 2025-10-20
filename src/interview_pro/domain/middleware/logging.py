import logging
from starlette.middleware.base import BaseHTTPMiddleware
from time import time

logger = logging.getLogger("request")

class RequestLoggerMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        start = time()
        response = await call_next(request)
        duration_ms = (time() - start) * 1000
        logger.info("%s %s -> %s (%.2f ms)",
                    request.method, request.url.path, response.status_code, duration_ms)
        return response
