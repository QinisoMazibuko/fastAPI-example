import time
from starlette.middleware.base import BaseHTTPMiddleware

class TimingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        request.state.start_time = time.time()
        response = await call_next(request)
        response.headers["X-Process-Time-ms"] = f"{(time.time()-request.state.start_time)*1000:.2f}"
        return response
