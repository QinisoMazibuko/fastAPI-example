import uuid
from fastapi import Header
from typing import Annotated

async def get_request_id(x_request_id: Annotated[str | None, Header()] = None) -> str:
    # accept client-provided id or generate one
    return x_request_id or str(uuid.uuid4())
