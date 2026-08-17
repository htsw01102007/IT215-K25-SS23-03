import time
import uuid
from fastapi import Request


async def custom_logging_middleware(request: Request, call_next):
    request_id = str(uuid.uuid4())
    start_time = time.time()


    response = await call_next(request)

    process_time = time.time() - start_time
    process_time_str = f"{process_time:.4f}s"


    response.headers["X-Request-ID"] = request_id
    response.headers["X-Process-Time"] = process_time_str


    print(
        f"[LOG] ReqID: {request_id} | Method: {request.method} | "
        f"Path: {request.url.path} | Status: {response.status_code} | "
        f"Time: {process_time_str}"
    )

    return response